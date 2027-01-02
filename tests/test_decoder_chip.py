import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "burst_sim"))
from decoder_chip import failures  # noqa: E402


def test_empty_input():
    empty = np.array([], dtype=np.int32)
    assert failures(empty, empty, empty, empty, "word") == 0
    assert failures(empty, empty, empty, empty, "stride", mask=0b1111) == 0


def test_windows_do_not_wrap_mod_256():
    # Previously (win << 30 | cid << 26) * (1 << 26) wrapped win mod 256.
    win = np.array([0, 256, 64516], dtype=np.int32)
    cid = np.array([0, 0, 0], dtype=np.int32)
    addr = np.array([42, 42, 42], dtype=np.int32)
    bit = np.array([3, 3, 3], dtype=np.int32)
    assert failures(win, cid, addr, bit, "word") == 0
    assert failures(win, cid, addr, bit, "stride", mask=0b1111) == 0


def test_same_window_collision_still_counted():
    win = np.array([64516, 64516, 64516], dtype=np.int64)
    cid = np.array([1, 1, 0], dtype=np.int64)
    addr = np.array([123, 123, 123], dtype=np.int64)
    bit = np.array([0, 5, 0], dtype=np.int64)
    assert failures(win, cid, addr, bit, "word") == 1


def test_bounds_assertions():
    with pytest.raises(AssertionError, match="key"):
        failures([0], [0], [1 << 26], [0], "word")
    with pytest.raises(AssertionError, match="cid"):
        failures([0], [16], [0], [0], "word")
    with pytest.raises(AssertionError, match="win"):
        failures([1 << 33], [0], [0], [0], "word")
