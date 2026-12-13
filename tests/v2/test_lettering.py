"""Confirm all glyphs, edited-clock text and the typography in the empty checkout."""

import numpy as np
from xcm.engine import canvas as sk

from xcm.v2.lettering import CUES, caption, export, title
from xcm.v2.lettering.han import CHINESE
from xcm.v2.lettering.roman import _WIDTHS
from xcm.v2.timeline import IN, OUT


def test_complete_cue_list_and_coverage():
    assert len(CUES) == 36
    previous = IN
    for a, b, zh, en in CUES:
        assert previous <= a < b <= OUT
        assert zh and set(zh.replace(" ", "")) <= set(CHINESE)
        assert en and set(en) <= set(_WIDTHS)
        previous = b


def test_sidecar_times(tmp_path):
    export(tmp_path)
    for language in ("zh", "en"):
        srt = (tmp_path / f"XCM-Ink-V2.{language}.srt").read_text(encoding="utf8")
        assert srt.startswith("1\n00:00:00,000 --> 00:00:01,233")
        assert "00:01:45,933 --> 00:01:47,733" in srt
        assert srt.count(" --> ") == len(CUES)
    ass = (tmp_path / "XCM-Ink-V2.ass").read_text(encoding="utf8")
    assert ass.count("Dialogue: ") == len(CUES) * 2


def test_fades_and_card(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    surface = sk.Surface(1280, 540)
    c = surface.getCanvas()
    c.clear(sk.ColorBLACK)
    caption(c, 137)
    assert not surface.toarray()[:, :, :3].any()
    caption(c, 2510)
    light = surface.toarray()[:, :, 1]
    assert not light[:420].any()
    assert light[425:485].max() > 235
    assert light[490:].max() > 235
    title(c, OUT)
    assert surface.toarray().min() == 255
    title(c, OUT + 80)
    assert surface.toarray()[140:270, 340:870, 0].min() < 10
    assert surface.toarray()[365:430, 380:900, 0].min() < 90
