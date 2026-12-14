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

    alphabet = set("".join(zh for _, _, zh, _ in CUES)) - {" "}
    assert len(alphabet) == 174
    assert alphabet == SCRIPT.keys() == SPACING.keys()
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
        # The single sweep of "one" should never fill a square like a compound.
        if ch == "一":
            assert .07 < len(y)/40000 < .15
            assert x.max() - x.min() > 3 * (y.max() - y.min())
        else:
            assert .15 < len(y)/40000 < .63, ch


def test_scrolls_fit_their_squares():
    from xcm.v2.lettering.couplets import glyph

    surface = sk.Surface(120, 120)
    c = surface.getCanvas()
    c.translate(60, 60)
    for ch in set("一家和睦四季平安福喜五路财神相照应八方福瑞进门庭"):
        c.clear(sk.ColorBLACK)
        c.drawPath(glyph(ch, 120), sk.Paint(Color=sk.ColorWHITE, AntiAlias=True))
        y, x = np.nonzero(surface.pixels()[:, :, 1] > 128)
        assert 0 < y.min() < y.max() < 119, ch
        assert 0 < x.min() < x.max() < 119, ch


def test_every_caption_clears_english_and_fades():
    # Crop only the vertical band, preserving the final field width and sampling.
    surface = sk.Surface(2560, 256)
    c = surface.getCanvas()
    c.scale(2, 2)
    c.translate(0, -412)
    for start, end, zh, _ in CUES:
        for frame, opacity in ((start, 1/3), (start+1, 2/3), (start+2, 1), (end-1, .5)):
            c.clear(sk.ColorBLACK)
            caption(c, frame)
            light = surface.pixels()[:, :, 1]
            assert abs(light.max().item() - 255*opacity) < 2, zh
            # The last eight frames of the reflection move both lines down.
            top = 36 if 2109 <= frame < 2117 else 16
            ink = light > 128*opacity
            assert ink[top+20:top+128].any() and ink[top+140:top+210].any(), zh
            assert not ink[top+128:top+140].any(), zh
            assert not ink[:top].any() and not ink[top+220:].any(), zh
            assert not ink[:, :352].any() and not ink[:, -352:].any(), zh


def test_seal_and_title_use_independent_hand(monkeypatch):
    from xcm.v2.lettering import running, brush

    # Both the large title and the small seal use the original display pen.
    def fail(*args, **kwargs):
        raise AssertionError("The title must not call the running hand")

    monkeypatch.setattr(running, "letter", fail)
    brush.hanzi.cache_clear()
    assert brush.hanzi("年", headline=True)
    assert brush.hanzi("出")
