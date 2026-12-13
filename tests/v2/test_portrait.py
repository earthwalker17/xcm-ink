"""Public checks on gesture timing and the projection used in the pupil shot."""

import numpy as np

from xcm.timeline import init_cpu
from xcm.v2.characters.portrait import IRIS_X
from xcm.v2.render import Stage
from xcm.v2.shots import power


def test_iris_brakes_on_the_same_eye():
    cameras = [power._camera(n) for n in range(2094, 2123)]
    x, y, scale = np.array(cameras).T
    center = x - IRIS_X*scale
    assert np.all(np.diff(scale) <= 0) and scale[-1] == 1
    assert np.max(np.abs(np.diff(center))) <= 10
    assert np.max(np.abs(np.diff(y))) <= 5
    assert cameras[-1] == cameras[-2]


def test_expression_leads_the_fist(monkeypatch):
    poses = {}

    def record(c, x, y, s, **pose):
        poses[round(pose["t"]*30)] = pose

    monkeypatch.setattr(power, "girl", record)
    for n in range(2162, 2260):
        power._healing_pose(None, n, *power._camera(n), .8)
    assert [n for n,p in poses.items() if p["blink"]] == [*range(2163,2184),2259]
    assert poses[2184]["look"] > .8
    assert poses[2184]["nod"] > poses[2185]["nod"]
    assert poses[2194]["smile"] == 0
    assert poses[2219]["smile"] > .5
    grip = [poses[n]["reach"].grip for n in range(2211,2220)]
    assert grip[0] == 0 and grip[-1] == 1
    assert all(a < b for a,b in zip(grip,grip[1:]))
    assert power._reach(2258).wrist[1] < power._reach(2226).wrist[1]
    assert power._reach(2259).wrist[1] > 300
    assert not power._reach(2269).lift and power._reach(2270).lift
    assert not power._reach(2303).palms and power._reach(2304).palms
    assert power._reach(2304).wrist[0] == 0


def test_seek_across_the_turn_and_ink_hit(tmp_path, monkeypatch):
    init_cpu()
    monkeypatch.chdir(tmp_path)
    stage = Stage(False)
    for n,other in ((2194,2225), (2319,1644), (3214,2300)):
        a = stage.frame(n, subtitles=False)
        assert np.ptp(a) > 140
        assert not np.array_equal(a, stage.frame(other, subtitles=False))
        np.testing.assert_array_equal(a, stage.frame(n, subtitles=False))
    assert not list(tmp_path.iterdir())
