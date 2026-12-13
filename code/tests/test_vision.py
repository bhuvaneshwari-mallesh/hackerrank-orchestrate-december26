"""Vision path tests. No network and no API key: the client is a stub."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent import tools as T  # noqa: E402
from agent.data import Dataset  # noqa: E402
from agent.vision import describe_media  # noqa: E402


class FakeSettings:
    vision_model = "stub/vision"
    text_model = "stub/text"


class FakeClient:
    """Records every call so a cache hit is provable, not assumed."""

    def __init__(self, text: str = "A blue poster reading 'Half price'.",
                 finish: str = "stop") -> None:
        self.settings = FakeSettings()
        self.calls: list[dict] = []
        self._text, self._finish = text, finish

    def chat(self, messages, **kw):
        self.calls.append({"messages": messages, **kw})
        return {"choices": [{"message": {"content": self._text},
                             "finish_reason": self._finish}]}


def _png(path: Path) -> None:
    from PIL import Image
    Image.new("RGB", (40, 30), (10, 60, 200)).save(path, format="JPEG")


def test_image_is_described_and_then_served_from_cache(tmp_path):
    img = tmp_path / "a.jpg"
    _png(img)
    client, cache = FakeClient(), tmp_path / "cache"

    first = describe_media(str(img), "image", client, cache)
    assert first["cached"] is False
    assert "Half price" in first["description"]
    assert len(client.calls) == 1

    second = describe_media(str(img), "image", client, cache)
    assert second["cached"] is True
    # The point of the cache: the same pixels are never paid for twice.
    assert len(client.calls) == 1


def test_cache_key_follows_content_not_filename(tmp_path):
    from PIL import Image
    a, b = tmp_path / "a.jpg", tmp_path / "b.jpg"
    _png(a)
    Image.new("RGB", (40, 30), (200, 10, 10)).save(b, format="JPEG")
    client, cache = FakeClient(), tmp_path / "cache"

    describe_media(str(a), "image", client, cache)
    describe_media(str(b), "image", client, cache)
    assert len(client.calls) == 2, "different images must not share a cache entry"


def test_image_is_sent_as_an_image_part(tmp_path):
    img = tmp_path / "a.jpg"
    _png(img)
    client = FakeClient()
    describe_media(str(img), "image", client, tmp_path / "cache")

    parts = client.calls[0]["messages"][0]["content"]
    kinds = [p["type"] for p in parts]
    assert "image_url" in kinds
    url = next(p["image_url"]["url"] for p in parts if p["type"] == "image_url")
    assert url.startswith("data:image/jpeg;base64,")


def test_truncated_description_is_flagged_and_not_cached(tmp_path):
    img = tmp_path / "a.jpg"
    _png(img)
    client = FakeClient(text="A blue poster rea", finish="length")
    cache = tmp_path / "cache"

    out = describe_media(str(img), "image", client, cache)
    assert out["truncated"] is True
    assert "partial" in out["note"]

    # A half-sentence must not be served later as the finished description.
    again = describe_media(str(img), "image", client, cache)
    assert again.get("cached") is not True
    assert len(client.calls) == 2


def test_missing_file_and_bad_kind_report_instead_of_raising(tmp_path):
    client = FakeClient()
    gone = describe_media(str(tmp_path / "nope.jpg"), "image", client, tmp_path / "c")
    assert "not found" in gone["error"]

    img = tmp_path / "a.jpg"
    _png(img)
    bad = describe_media(str(img), "pdf", client, tmp_path / "c")
    assert "unsupported" in bad["error"]
    assert client.calls == [], "nothing should be sent for unusable media"


def test_describe_creative_reports_absent_media_as_data(tmp_path):
    """An ad whose file is missing must come back as information the model can
    act on, not an exception that kills the case."""
    ds = Dataset()
    row = ds.db["ads"].execute(
        "SELECT ad_id FROM ads WHERE media_path IS NULL OR media_path = '' LIMIT 1"
    ).fetchone()
    if row is None:
        pytest.skip("every ad in this dataset has a media_path")
    out = T.describe_creative(row["ad_id"], FakeClient(), tmp_path / "c", ds=ds)
    assert "error" in out


def test_unknown_ad_is_reported():
    out = T.describe_creative("ad_does_not_exist", FakeClient(), "/tmp/c",
                              ds=Dataset())
    assert out["error"] == "unknown ad_id"


def test_vision_absent_from_toolset_degrades_to_a_message():
    """A run built without a client must not crash if the model calls it."""
    from agent.tool_schemas import build_toolset
    funcs = build_toolset("case_01", Dataset())
    out = funcs["describe_creative"](ad_id="ad_12")
    assert "not available" in out["error"]


def test_schema_exposes_only_ad_id():
    from agent.tool_schemas import TOOLS
    fn = next(t["function"] for t in TOOLS
              if t["function"]["name"] == "describe_creative")
    props = fn["parameters"]["properties"]
    # case_id stays closed over, as with every other tool.
    assert set(props) == {"ad_id"}
    assert fn["parameters"]["additionalProperties"] is False
