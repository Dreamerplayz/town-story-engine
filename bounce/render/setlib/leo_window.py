"""leo_window: outside Leo's house at night, at the big kitchen window (saved set). House front at y 0 with an opening
x -7..7, z 2.2..10; inside, warm light, the family table (four plates) at y -8.5. People inside stand at y about -3.
Outside: lawn and hedges, the street and lit houses at +y (reverse shots). Built 2026-12-28."""
import importlib.util
import os

import maze_kit as M
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway


def _kitchen():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "leo_kitchen.py")
    s = importlib.util.spec_from_file_location("leo_kitchen_mod", p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def build(rng, lk):
    plane("lw_lawn", -300, 0, 300, 24, 0.0, S.grass_mat())
    plane("lw_road", -300, 24, 300, 42, 0.0, S.asphalt_mat())
    plane("lw_lawn2", -300, 42, 300, 300, 0.0, S.grass_mat("grass2"))
    plane("lw_lawn3", -300, -100, 300, -15, 0.0, S.grass_mat("grass3"))
    plane("lw_floor", -15, -15, 15, 0, 0.02, K.checker_mat("lw_tile", "#fdf6e8", "#8fd0c8", 2.4))
    F = Batch("lw_front")
    side, white, line = mat("lw_siding", "#7fa3c7", 0.8), mat("lw_white", "#f8fafc", 0.5), mat("lw_line", "#5f82a6", 0.8)
    H = 13.0
    for (x0, x1, z0, z1) in ((-20, -7, 0, H), (7, 20, 0, H), (-7, 7, 0, 2.2), (-7, 7, 10, H)):
        F.box(((x0 + x1) / 2, -0.3, (z0 + z1) / 2), (x1 - x0, 0.6, z1 - z0), side)
        z = z0 + 0.8
        while z < z1:
            F.box(((x0 + x1) / 2, 0.02, z), (x1 - x0, 0.1, 0.1), line)
            z += 0.8
    for x in (-7.2, 7.2):
        F.box((x, 0.15, 6.1), (0.7, 0.5, 8.6), white)
    F.box((0, 0.15, 10.2), (15.6, 0.6, 0.7), white)
    F.box((0, 0.35, 2.0), (15.6, 1.1, 0.5), white)
    F.box((0, 0.6, 1.1), (14.0, 1.2, 1.4), mat("lw_boxwood", "#8a5a35", 0.8))
    fl = [mat("lw_fl%d" % i, c, 0.7) for i, c in enumerate(("#ff6b8b", "#ffd23f", "#ffffff"))]
    for k in range(26):
        F.box((-6.6 + k * 0.53, 0.7, 1.95), (0.4, 0.4, 0.35), fl[k % 3])
    F.box((0, 0.6, H + 0.5), (43, 3.0, 1.0), mat("lw_eave", "#3a4668", 0.8))
    for k in range(6):
        F.box((0, -1.6 - k * 1.5, H + 1.4 + k * 1.1), (42 - k * 1.2, 1.7, 1.2), mat("lw_roof", "#4a5580", 0.8))
    cutaway(F.build(), (0, -0.2, 0), (0, 1, 0))
    R = Batch("lw_room")
    wall, wain, trim = mat("lw_wall", "#ffe3a3", 0.8), mat("lw_wain", "#4fb3a5", 0.6), mat("lw_trim", "#fffaf0", 0.5)
    for (cx, cy, sx, sy) in ((0, -15.2, 30, 0.4), (-15.2, -7.6, 0.4, 15.2), (15.2, -7.6, 0.4, 15.2)):
        R.box((cx, cy, 1.8), (sx, sy, 3.6), wain)
        R.box((cx, cy, 7.8), (sx, sy, 8.4), wall)
    for k, (x, c) in enumerate(((-9, "#86d0f5"), (-5.5, "#ff9f9f"), (6, "#a3e6a1"), (9.5, "#c6b3ff"))):
        R.box((x, -14.9, 7.4), (2.6, 0.2, 2.4 + 0.5 * (k % 2)), mat("lw_frame", "#8a5a35", 0.5))
        R.box((x, -14.75, 7.4), (2.1, 0.1, 1.9 + 0.5 * (k % 2)), mat("lw_pic%d" % k, c, 0.6))
    R.box((0, -7.5, 12.1), (30, 15, 0.3), mat("lw_ceil", "#fffaf0", 0.8))
    R.cone((0, -8.5, 9.8), 1.6, 0.5, 1.2, emit_mat("lw_lamp", "#ffe0a8", 3.0), sides=14)
    R.build()
    _kitchen().table(4, y=-8.6)
    m = M.materials(lk)
    T = Batch("lw_street")
    M.houses(T, m, rng, [(-34, 56, 180, 1.3), (-8, 58, 180, 1.4), (18, 56, 180, 1.3), (44, 58, 180, 1.4), (-60, 60, 180, 1.3)], night=True)
    hedge = mat("lw_hedge", "#2f7d4a", 0.9)
    for x in (-13, -10.5, 10.5, 13, 16):
        T.box((x, 1.9, 1.1), (2.3, 1.8, 2.2), hedge)
    leaf, trunk = mat("lw_leaf", "#2e7a55", 0.9), mat("lw_trunk", "#6b4630", 0.9)
    for (x, y, s) in ((-24, 14, 1.3), (25, 16, 1.4), (-20, 48, 1.4), (6, 50, 1.2), (32, 48, 1.3)):
        S.voxel_pine(T, x, y, s, leaf, trunk)
    dash = mat("lw_dash", "#ffe07a", 0.7)
    for k in range(-20, 21):
        T.box((k * 6.0, 33, 0.04), (3.0, 0.35, 0.05), dash)
    T.build()
    S.point((0, -5.0, 10.4), "#ffce8a", 1700.0, 1.0)
    p = S.point((0, -1.5, 7.0), "#ffcf90", 900.0, 2.5)
    p.data.use_shadow = False
    p = S.point((-9, 10, 6), "#ffe0c0", 1100.0, 4.0)
    p.data.use_shadow = False
    p = S.point((0, 9, 7), "#a9c6ff", 700.0, 5.0)
    p.data.use_shadow = False
