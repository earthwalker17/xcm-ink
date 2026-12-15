"""Check the turning head without a movie or stored drawings."""

from math import cos, radians, sin

import numpy as np
import pytest

from xcm.engine import canvas
from xcm.timeline import init_cpu
from xcm.v2.characters import figure, turn
from xcm.v2.characters.village_head import View


@pytest.mark.parametrize("yaw", [0, 42, 83, 90, 107])
def test_cheek_outline_tracks_the_tangent_through_profile(yaw):
    view = View(yaw, 8)
    # An independent angular sweep of the cheek section brackets the
    # silhouette even when the camera sees the back of the head.
    points = [view.project(89*cos(radians(a)), 39, 25.5+72.5*sin(radians(a)))
              for a in range(360)]
    for side in (-1, 1):
        x, y = view.jaw(side)[0]
        extreme = max(points, key=lambda p: side*p[0])
        assert x == pytest.approx(extreme[0], abs=.005)
        assert y == pytest.approx(extreme[1], abs=.13)
        opposite = View(-yaw, 8).jaw(-side)[0]
        assert opposite == pytest.approx((-x, y))


def test_jaw_narrows_to_the_chin_and_the_ear_passes_the_pivot():
    for yaw in range(108):
        view = View(yaw, 5)
        width = np.array(view.jaw(1))[:, 0] - np.array(view.jaw(-1))[:, 0]
        assert np.all(np.diff(width) < 0)
        assert 19 < width[-1] < 25
    assert View(-60, 0).ear(1)[0][0] > 0
    assert View(-107, 0).ear(1)[0][0] < 0


def test_waking_goes_beyond_profile_and_unmasks_the_near_eye_first():
    def eyes(n):
        view = View(figure._wake_turn(n), 0)
        return tuple(view.socket(side)[2] > 0 for side in (-1, 1))

    assert eyes(1634) == (True, True)
    assert eyes(1643) == (False, True)
    assert all(eyes(n) == (False, False) for n in range(1649, 1656))
    assert eyes(1659) == (False, True)
    assert eyes(1666) == (True, True)


def test_clasp_turn_uses_the_same_head_at_increasing_angles(monkeypatch):
    init_cpu()
    surface = canvas.Surface(64, 64)
    c = surface.getCanvas()
    c.scale(.05, .05)
    angles = []

    def observe(c, t, view, lag, **expression):
        assert expression["prayer"] and expression["blink"] == 1
        angles.append(view.yaw)

    monkeypatch.setattr(turn, "portrait", observe)
    for n in (2310, 2311, 2314, 2315, 2318, 2319):
        turn.prayer_turn(c, n)
    assert np.all(np.diff(angles) > 0)
    assert angles[0] == 0 and angles[-1] > 75
