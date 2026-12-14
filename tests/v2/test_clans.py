"""Composition checks on the three depth planes and the release into the wide."""

import numpy as np

from xcm.timeline import init_cpu
from xcm.v2.render import Stage
from xcm.v2.shots.battle import _down_pose


def test_rise_hold_and_fall():
    poses = np.array([_down_pose(n) for n in range(668, 789)])
    assert _down_pose(708) == _down_pose(746)
    assert _down_pose(668)[0] < _down_pose(707)[0]
    assert _down_pose(747)[1] < _down_pose(758)[1] < _down_pose(768)[1]
    assert _down_pose(768) == _down_pose(788)
    assert np.abs(np.diff(poses[:, :2], axis=0)).max() < 11


def test_painted_faces_stay_clear_at_the_lock():
    init_cpu()
    stage = Stage(final=False)
    for n in (620, 622, 625):
        film = stage.frame(n, subtitles=False)
        for left, right in ((282, 426), (680, 865)):
            pixels = film[130:270, left:right].astype(int)
            pigment = pixels[:, :, 0] - pixels[:, :, 1]
            assert (pigment > 52).sum() > 1000
