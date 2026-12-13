"""U13. A hand-lettered title with dry bristle trails and spreading sumi drops."""

from functools import lru_cache
from math import cos, sin, pi
from random import Random

import cv2 as cv
import numpy as np
import skia as sk

from .brush import hanzi
from .roman import roman

_LINEAR = sk.SamplingOptions(sk.FilterMode.kLinear)


def _smooth(t):
    t = min(1., max(0., t))
    return t*t*(3-2*t)


def _mask(alpha):
    """An alpha-only image keeps the moving layers inexpensive."""
    return sk.Image.fromarray(alpha.reshape(*alpha.shape, 1), colorType=sk.kAlpha_8_ColorType,
                              alphaType=sk.kPremul_AlphaType)


def _noise(rng, shape, dx, dy):
    h, w = shape
    knots = rng.standard_normal((h//dy + 2, w//dx + 2), dtype="f")
    return cv.resize(knots, (w, h), interpolation=cv.INTER_CUBIC)


@lru_cache(maxsize=6)
def _mark(ch, seed):
    """Catch the paper's irregular valleys along the direction of the brush."""
    rng = np.random.default_rng(seed)
    s = 480
    surf = sk.Surface(s, s)
    c = surf.getCanvas()
    c.clear(sk.ColorTRANSPARENT)
    c.translate(s/2, s/2)
    c.scale(35, 35)
    path = hanzi(ch, headline=ch == "年")
    white = sk.Paint(Color=sk.ColorWHITE, AntiAlias=True)
    if ch in "有熊":
        white.setStyle(sk.Paint.kStrokeAndFill_Style)
        white.setStrokeWidth(.18 if ch == "熊" else .12)
    c.drawPath(path, white)
    cover = surf.toarray(colorType=sk.kRGBA_8888_ColorType)[:, :, 3]
    y, x = np.indices(cover.shape, dtype="f")

    def scatter():
        return (4.6*_noise(rng, cover.shape, 55, 30) + 2.1*_noise(rng, cover.shape, 15, 21)
                + 1.1*_noise(rng, cover.shape, 4, 2) + rng.standard_normal(cover.shape, dtype="f"))

    dx, dy = scatter(), scatter()
    edge = cv.remap(cover, x+dx, y+dy, cv.INTER_LINEAR)
    direction = _noise(rng, cover.shape, 2, 32)
    grain = cv.remap(direction, x + dx*.69, y + dy*.55, cv.INTER_LINEAR)
    cloud = _noise(rng, cover.shape, 28, 28)
    dry = _noise(rng, cover.shape, 81, 76) * .12 + y/s
    shade = np.clip(1.21 - .47*dry + .12*cloud + .11*grain, .10, 1)
    tooth = np.maximum(0, .69*grain + 1.3*dry - 1.72)**2
    alpha = np.clip(edge * (shade - tooth*.61), 0, 255).astype("uint8")
    return _mask(alpha)


@lru_cache(maxsize=4)
def _bloom(seed):
    """Anisotropic lobes meet pools of dilute ink at the advancing wet edge."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[-180:180, -180:180].astype("f")
    radius = np.hypot(x, y)
    angle = np.arctan2(y, x)
    field = np.full_like(radius, 95.)
    for f, a in ((4, 10), (7, 8), (13, 5), (23, 6), (51, 4), (87, 3)):
        field += a * np.sin(f*angle + rng.uniform(-pi, pi))
    field += 6*_noise(rng, x.shape, 11, 12) + 2*_noise(rng, x.shape, 3, 3)
    r = radius / field
    pool = np.clip(1.35-r, 0, .8)
    pool += .15*np.exp(-((r-.8)*10)**2)
    pool += .18*_noise(rng, x.shape, 28, 23)
    pool *= np.clip((1.73-r)*2, 0, 1)
    return _mask(cv.GaussianBlur(np.clip(pool*247, 0, 255).astype("uint8"), (17, 17), 3.1))


def _print(c, image, x, y, w, h, angle, strength):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(w/image.width(), h/image.height())
    c.drawImage(image, -image.width()/2, -image.height()/2, _LINEAR,
                sk.Paint(AntiAlias=True, Color=sk.ColorBLACK, Alphaf=strength))
    c.restore()


def _seal(c, alpha):
    def ink(value):
        return sk.Paint(Color=sk.ColorSetARGB(round(255*alpha), value, value, value),
                        AntiAlias=True)
    c.save()
    c.translate(617, 86)
    c.rotate(-6)
    rng = Random(67)
    for i in range(3):
        a = -pi/2 + (i-1)*.64
        c.drawCircle(45*cos(a), 44*sin(a), 6.8-i*.26, ink(33))
    outline = []
    for j in range(100):
        a = j*2*pi/100
        r = 33 + rng.uniform(-1, 1)
        outline.append((r*cos(a), r*sin(a)))
    c.drawPath(sk.Path().addPoly(outline, True), ink(27))
    for i in range(2):
        color = ink(255)
        color.setStyle(sk.Paint.kStroke_Style)
        color.setStrokeWidth(.86)
        c.drawArc(sk.Rect.MakeLTRB(-30, -30, 30, 30), 40+i*180, 154, False, color)
    for ch, x, y, s in (("熊", 0, -11, 2.23), ("出", -11, 10, 1.86), ("没", 10, 10, 1.82)):
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        c.drawPath(hanzi(ch), ink(255))
        c.restore()
    c.restore()


def _flourishes(c, t):
    rng = Random(1277)
    for sweep in (True, False):
        for _ in range(176):
            opacity = rng.uniform(12, 95)
            p = sk.Paint(Color=sk.ColorSetARGB(round(opacity*t), 20, 19, 18), AntiAlias=True,
                         Style=sk.Paint.kStroke_Style, StrokeWidth=rng.uniform(.16, 1.35))
            if sweep:
                r = rng.uniform(-1, 1)
                x = rng.uniform(941, 983)
                y = rng.uniform(111, 176)
                path = sk.Path().moveTo(878+r*10, 256+r*5).cubicTo(
                    918, 220+13*r, 963, 321+28*r, 986+15*r, 253+9*r)
                path.cubicTo(1005+13*r, 213, 922+26*r, 187, x, y)
            else:
                x = 390+rng.uniform(-9, 10)
                path = sk.Path().moveTo(x, 244).quadTo(
                    x-9+rng.uniform(-4, 5), 287, x-12, rng.uniform(282, 350))
            c.drawPath(path, p)


def card(c, frame):
    """A wet title rises from the white-out and settles into the paper."""
    c.clear(sk.ColorWHITE)
    if frame == 0:
        return
    t = frame / 101
    for i, (x, y, d, strength) in enumerate((
        (107, -9, 378, .23), (84, 534, 230, .14), (398, 578, 324, .26),
        (962, 432, 219, .37), (1063, 121, 156, .12), (1202, 472, 288, .15),
        (186, 349, 78, .34), (223, 295, 26, .37), (1174, 58, 56, .24),
    )):
        growth = (.35 + .55*_smooth((frame-i)/36) + .24*t)
        _print(c, _bloom(i % 4), x, y, d*growth, d*growth, 77*i, strength*_smooth(frame/26))
    _seal(c, _smooth((frame-3)/9))
    _flourishes(c, _smooth((frame-8)/10))
    for i, (ch, x, y, w, h, rot) in enumerate((
        ("年", 374, 208, 238, 252, -8), ("年", 527, 219, 156, 166, -2),
        ("有", 662, 213, 190, 187, -6), ("熊", 821, 193, 248, 235, -5),
    )):
        a = _smooth((frame - 2*i)/9)
        _print(c, _mark(ch, 98+i), x, y, w, h, rot, a)
    for string, y, size, tracking, onset in (
        ("BOONIE BEARS: THE HIDDEN PROTECTOR", 316, 13.6, 1.5, 6),
        ("UNOFFICIAL AI ANIMATION STUDY", 383, 15.8, 2.45, 8),
        ("Original film and characters © Fantawild Animation", 415, 12.5, .94, 8),
    ):
        color = sk.ColorSetARGB(round(239*_smooth((frame-onset)/12)), 20, 20, 21)
        roman(c, string, 640, y, size, color, tracking)
