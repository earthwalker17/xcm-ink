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


def test_running_hand_coverage_and_spacing():
    from xcm.v2.lettering.running import SCRIPT, SPACING, letter

    pilots = [CUES[i-1][2] for i in (1,2,3,10)]
    assert set("".join(pilots)) <= SCRIPT.keys() == SPACING.keys()
    for ch in SCRIPT:
        surface = sk.Surface(256,256)
        c = surface.getCanvas()
        c.clear(sk.ColorBLACK)
        c.translate(128,128)
        c.scale(20,20)
        c.drawPath(letter(ch), sk.Paint(Color=sk.ColorWHITE, AntiAlias=True))
        y,x = np.nonzero(surface.pixels()[:,:,1] > 128)
        assert 0 < y.min() < y.max() < 255, ch
        assert 0 < x.min() < x.max() < 255, ch
        assert .15 < len(y)/40000 < .63, ch


def test_pilot_lines_keep_english_clear_and_the_seal_independent(monkeypatch):
    from xcm.v2.lettering import running, brush

    surface = sk.Surface(2560,1080)
    c = surface.getCanvas()
    c.scale(2,2)
    for i in (1,2,3,10):
        start,end = CUES[i-1][:2]
        c.clear(sk.ColorBLACK)
        caption(c,(start+end)//2)
        ink = surface.pixels()[:,:,1] > 128
        assert ink[860:968].any() and ink[980:1050].any()
        assert not ink[968:980].any()
        assert not ink[:840].any() and not ink[1060:].any()

    # Both the large title and the small seal use the original display pen.
    def fail(*args, **kwargs):
        raise AssertionError("The title must not call the running hand")

    monkeypatch.setattr(running, "letter", fail)
    brush.hanzi.cache_clear()
    assert brush.hanzi("年", headline=True)
    assert brush.hanzi("出")
