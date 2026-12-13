"""Look at an ad's actual creative with the vision model.

The text model reasons over evidence; it cannot see a .jpg or an .mp4. This
module turns one media file into a grounded text description and caches it
by file content, because the same ad appears in many cases and the pixels
never change between them. A cache hit costs nothing.

Video is sampled as a small strip of frames rather than sent whole: the
segment metrics in the dataset already carry the quantitative story, so what
the model needs from the file is what is actually shown and when.
"""
from __future__ import annotations

import base64
import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from .llm_client import OpenRouterClient

VISION_PROMPT = (
    "You are describing one advertisement's creative so another analyst, who "
    "cannot see it, can reason about which creative element drives a result.\n\n"
    "Describe only what is actually visible. Be concrete and specific: the "
    "subject and setting, people shown and what they are doing, any text or "
    "price or badge that appears and its exact wording, the product's framing "
    "and prominence, colour and lighting, and the overall style. Quote on-image "
    "text verbatim rather than paraphrasing it.\n\n"
    "Do not speculate about performance, audience, or effectiveness, and do not "
    "recommend anything. If something is unclear or illegible, say so plainly "
    "instead of guessing at it."
)

VIDEO_PROMPT = (
    "These frames are sampled in order from one video ad, evenly spaced across "
    "its duration. Each is labelled with its timestamp.\n\n"
    + VISION_PROMPT
    + "\n\nAlso describe what changes across the frames: what opens the ad, when "
    "the product first appears, when any text or price appears, and what closes "
    "it. Refer to timestamps as given (e.g. 'at 0:04'). Do not invent anything "
    "that happens between the frames you were given."
)

MAX_FRAMES = 4
MAX_EDGE = 768  # keeps one image a few hundred tokens rather than thousands


def _file_key(path: Path, kind: str) -> str:
    h = hashlib.sha256()
    h.update(kind.encode())
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:32]


def _downscale_to_data_url(path: Path) -> str | None:
    """JPEG data URL, longest edge capped. Returns None if it cannot be read."""
    try:
        from PIL import Image
    except ImportError:
        data = path.read_bytes()
        return "data:image/jpeg;base64," + base64.b64encode(data).decode()
    try:
        with Image.open(path) as im:
            im = im.convert("RGB")
            if max(im.size) > MAX_EDGE:
                scale = MAX_EDGE / max(im.size)
                im = im.resize((max(1, int(im.width * scale)),
                                max(1, int(im.height * scale))))
            buf = tempfile.SpooledTemporaryFile(max_size=1 << 24)
            im.save(buf, format="JPEG", quality=82)
            buf.seek(0)
            return "data:image/jpeg;base64," + base64.b64encode(buf.read()).decode()
    except Exception:
        return None


def _video_duration_s(path: Path) -> float | None:
    probe = shutil.which("ffprobe")
    if not probe:
        return None
    try:
        out = subprocess.run(
            [probe, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", str(path)],
            capture_output=True, text=True, timeout=60,
        )
        return float(out.stdout.strip()) if out.returncode == 0 else None
    except (ValueError, OSError, subprocess.SubprocessError):
        return None


def _extract_frames(path: Path, out_dir: Path) -> list[tuple[float, Path]]:
    """Evenly spaced frames with their timestamps. Empty list if unavailable."""
    ff = shutil.which("ffmpeg")
    if not ff:
        return []
    dur = _video_duration_s(path)
    if not dur or dur <= 0:
        return []
    # Sample inside the clip, away from a black first/last frame.
    stamps = [dur * (i + 0.5) / MAX_FRAMES for i in range(MAX_FRAMES)]
    frames: list[tuple[float, Path]] = []
    for i, t in enumerate(stamps):
        dest = out_dir / f"f{i}.jpg"
        try:
            r = subprocess.run(
                [ff, "-v", "error", "-ss", f"{t:.3f}", "-i", str(path),
                 "-frames:v", "1", "-vf", f"scale='min({MAX_EDGE},iw)':-2",
                 "-y", str(dest)],
                capture_output=True, timeout=120,
            )
        except (OSError, subprocess.SubprocessError):
            continue
        if r.returncode == 0 and dest.exists() and dest.stat().st_size > 0:
            frames.append((t, dest))
    return frames


def _mmss(seconds: float) -> str:
    return f"{int(seconds) // 60}:{int(seconds) % 60:02d}"


def describe_media(
    abspath: str,
    kind: str,
    client: OpenRouterClient,
    cache_dir: Path,
    case_id: str | None = None,
) -> dict[str, Any]:
    """Describe one image or video. Cached by file content, so an ad shared
    across cases is paid for once."""
    path = Path(abspath)
    if not path.exists():
        return {"error": "media file not found", "media_path": abspath}
    if kind not in ("image", "video"):
        return {"error": f"unsupported media kind: {kind}"}

    cache_dir.mkdir(parents=True, exist_ok=True)
    key = _file_key(path, kind)
    cached = cache_dir / f"{key}.json"
    if cached.exists():
        try:
            hit = json.loads(cached.read_text(encoding="utf-8"))
            hit["cached"] = True
            return hit
        except json.JSONDecodeError:
            pass  # rewrite it below

    parts: list[dict[str, Any]] = []
    if kind == "image":
        url = _downscale_to_data_url(path)
        if not url:
            return {"error": "could not read image", "media_path": abspath}
        parts = [{"type": "text", "text": VISION_PROMPT},
                 {"type": "image_url", "image_url": {"url": url}}]
    else:
        with tempfile.TemporaryDirectory() as td:
            frames = _extract_frames(path, Path(td))
            if not frames:
                return {"error": "could not extract video frames; "
                                 "ffmpeg unavailable or file unreadable",
                        "media_path": abspath}
            parts = [{"type": "text", "text": VIDEO_PROMPT}]
            for t, fp in frames:
                url = _downscale_to_data_url(fp)
                if not url:
                    continue
                parts.append({"type": "text", "text": f"Frame at {_mmss(t)}:"})
                parts.append({"type": "image_url", "image_url": {"url": url}})
            if len(parts) == 1:
                return {"error": "no frame could be encoded", "media_path": abspath}

    resp = client.chat(
        [{"role": "user", "content": parts}],
        purpose="describe_creative",
        case_id=case_id,
        model=client.settings.vision_model,
        max_tokens=1800,
    )
    choice = (resp.get("choices") or [{}])[0]
    text = (choice.get("message") or {}).get("content") or ""
    # This model spends reasoning tokens from the same budget, so a low cap
    # truncates the description mid-sentence. Say so rather than passing a
    # half-sentence off as the whole creative, and do not cache it.
    truncated = choice.get("finish_reason") == "length"
    out = {
        "media_path": abspath,
        "media_kind": kind,
        "description": text.strip(),
        "frames_sampled": (len(parts) - 1) // 2 if kind == "video" else 1,
        "cached": False,
    }
    if truncated:
        out["truncated"] = True
        out["note"] = ("the description was cut off by the token limit; treat "
                       "it as partial and do not infer what was not described")
    if out["description"] and not truncated:
        cached.write_text(json.dumps(out), encoding="utf-8")
    return out
