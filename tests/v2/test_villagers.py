"""Camera and focus changes around the supporting cast, without private footage."""
import cv2 as cv
import numpy as np
import pytest

from xcm.timeline import init_cpu
from xcm.v2.characters import pond, rumour
from xcm.v2.render import Stage
from xcm.v2.shots import power


def test_two_different_runs_and_a_rack_focus():
    strides = np.array([[pond.stride(n, child) for n in range(1485, 1524)]
                        for child in (False, True)])
    # The two runners should not mirror each other's feet on every step.
    assert np.all(strides.min(axis=1) < -.95)
    assert np.all(strides.max(axis=1) > .95)
    assert np.count_nonzero(strides[0] * strides[1] < 0) >= 12

    init_cpu()
    stage = Stage(False)

    def sharpness(n):
        image = stage.frame(n, subtitles=False)[:, :, 1]
        flower = image[115:360, 274:485]
        palm = image[130:335, 540:722]
        return [cv.Laplacian(part, cv.CV_32F).var() for part in (flower, palm)]

    early, hand = sharpness(1540)
    late, outstretched = sharpness(1555)
    assert late < early / 2
    assert outstretched > .75 * hand
    np.testing.assert_array_equal(sharpness(1540), [early, hand])


def test_both_groups_follow_the_village_through_defocus(monkeypatch):
    init_cpu()
    stage = Stage(False)
    offsets = []

    def record(c, n=None):
        offsets.append(c.p.transform().map(0., 0.))

    for draw in ("_reflection_village", "activity", "kindness"):
        monkeypatch.setattr(power, draw, record)
    for n in (2010, 2024, 2065, 2066, 2080):
        offsets.clear()
        stage.frame(n, subtitles=False)
        assert len(offsets) == 3
        for offset in offsets:
            assert offset == pytest.approx((-2.9 * (n - 2010), 0))


def test_whip_pan_holds_then_leaves_the_scholar_at_the_edge():
    init_cpu()
    stage = Stage(False)
    path = [rumour.pan(n) for n in range(2625, 2655)]
    assert path[3] == path[4]
    assert min(np.diff(path)) < -150
    assert max(np.diff(path)) <= 0
    # His dark sleeve used to vanish while still in the left foreground.
    for n in (2633, 2634, 2654):
        gown = stage.frame(n, subtitles=False)[278:385, :86, 1]
        assert (gown < 145).mean() > .8
