"""ghost_train: inside the midnight train (saved set). The aisle runs along y; the camera at +y looks down it at rows
of high-backed seats facing it, and at the far end (0, -9.5) one last seat alone under a spotlight, its brass plate
blank (props seat letters fill it). Seat rows: x +-5.6, y 2, 9, 16 ... seat top 1.7. Built 2026-12-28."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway

ROWS = tuple(range(2, 66, 7))
NAMES = "ROSE GUS PEARL OTTO IVAN MAE FINN ADA HUGO JUNE THEA ABEL NELL OSCAR RUTH WADE CORA SID EDNA RAY".split()


def seat(B, m, x, y, w=2.9, h=8.0, big=False):
    B.box((x, y, 0.75), (w, 2.4, 1.5), m["wood"])
    B.box((x, y + 0.1, 1.6), (w - 0.3, 2.2, 0.3), m["red"])
    B.box((x, y - 1.35, h / 2), (w, 0.5, h), m["wood"])
    B.box((x, y - 1.05, (h - 1.6) / 2 + 0.9), (w - 0.6, 0.2, h - 3.4), m["red"])
    B.box((x, y - 1.35, h + 0.15), (w + 0.4, 0.8, 0.35), m["gold"])
    for sx in (-1, 1):
        B.box((x + sx * (w / 2 + 0.1), y - 0.1, 1.5), (0.35, 2.4, 3.0), m["wood"])
        B.box((x + sx * (w / 2 + 0.1), y - 0.1, 3.05), (0.5, 2.5, 0.2), m["gold"])


def build(rng, lk):
    m = dict(wood=mat("gt_wood", "#4a2e3a", 0.5), red=mat("gt_red", "#8c1f3a", 0.85), gold=mat("gt_gold", "#c99a3a", 0.3))
    wall, wain = mat("gt_wall", "#27406b", 0.7), mat("gt_wain", "#3a2338", 0.6)
    plane("gt_floor", -9, -13, 9, 80, 0.0, S._noise_mat("gt_planks", "#3a2c48", "#463552", scale=7.0, rough=0.4))
    B = Batch("gt_carpet")
    B.box((0, 33, 0.03), (3.6, 92, 0.06), mat("gt_carpet", "#a3183a", 0.95))
    for sx in (-1, 1):
        B.box((sx * 1.95, 33, 0.035), (0.25, 92, 0.07), m["gold"])
    plate = mat("gt_plate", "#1c1530", 0.5)
    for y in ROWS:
        for sx in (-1, 1):
            seat(B, m, sx * 5.6, y)
            B.box((sx * 5.6, y - 1.0, 6.9), (2.5, 0.15, 0.95), m["gold"])
            B.box((sx * 5.6, y - 0.93, 6.9), (2.3, 0.1, 0.75), plate)
    seat(B, m, 0, -9.5, w=5.0, h=10.0)                       # the last seat
    B.box((0, -10.55, 6.6), (4.8, 0.2, 2.3), m["gold"])
    B.box((0, -10.45, 6.6), (4.4, 0.16, 1.9), plate)
    B.build()
    i = 0
    for y in ROWS[:6]:
        for sx in (-1, 1):
            K.text(NAMES[i % len(NAMES)], (sx * 5.6, y - 0.86, 6.9), 0.62, "#ffe2a0", emit=1.4)
            i += 1
    glass = emit_mat("gt_glass", "#3fd6d6", 0.75)
    streak = emit_mat("gt_streak", "#d8fffb", 1.6)

    def side(sx):
        W = Batch("gt_side")
        W.box((sx * 9.2, 33, 1.6), (0.4, 94, 3.2), wain)
        W.box((sx * 9.2, 33, 10.2), (0.4, 94, 3.6), wall)
        W.box((sx * 9.35, 33, 5.8), (0.1, 94, 5.4), glass)
        W.box((sx * 8.95, 33, 3.3), (0.3, 94, 0.3), m["gold"])
        W.box((sx * 8.95, 33, 8.4), (0.3, 94, 0.3), m["gold"])
        for k in range(28):
            W.box((sx * 9.25, rng.uniform(-10, 70), rng.uniform(3.8, 8.0)), (0.1, rng.uniform(1.5, 5), 0.1), streak)
        for y in range(-12, 80, 7):
            W.box((sx * 9.1, y + 1.5, 5.8), (0.5, 1.3, 5.4), wall)
        cutaway(W.build(), (sx * 8.9, 0, 0), (-sx, 0, 0))
    side(-1)
    side(1)
    E = Batch("gt_end")
    E.box((0, -13.2, 6.0), (18.6, 0.4, 12.0), wall)
    for sx in (-1, 1):
        E.box((sx * 5.9, -12.9, 6.0), (3.6, 0.2, 6.5), glass)
        E.box((sx * 5.9, -12.8, 6.0), (0.25, 0.2, 6.5), m["gold"])
    cutaway(E.build(), (0, -13.0, 0), (0, 1, 0))
    F = Batch("gt_front")
    F.box((0, 80.2, 6.0), (18.6, 0.4, 12.0), wall)
    F.box((0, 79.9, 4.5), (4.0, 0.2, 9.0), glass)
    F.build()
    lamp = emit_mat("gt_lamp", "#ffd98a", 4.0)
    C = Batch("gt_ceiling")
    C.box((0, 33, 12.2), (18.8, 94, 0.4), wall)
    for y in range(-5, 78, 7):
        C.box((0, y, 11.8), (18.4, 0.6, 0.4), m["gold"])
        C.cone((0, y + 3.5, 11.2), 0.9, 0.5, 0.8, lamp, sides=10)
    cutaway(C.build(shadows=False), (0, 0, 12.0), (0, 0, -1))
    for y in (6, 20, 34, 48):
        S.point((0, y, 10.4), "#ffd9a0", 650.0, 0.8)
    for (x, y, z, e, c) in ((-3, 9, 7, 420, "#cfe2ff"), (3, 9, 7, 420, "#e2d2ff"), (0, 24, 7, 500, "#bfe9ff"), (0, 2, 6, 380, "#ffe2c0"), (0, 14, 6, 480, "#ffe2c0"),
                            (-7.5, -3, 6, 300, "#46fff0"), (7.5, -3, 6, 300, "#46fff0")):
        p = S.point((x, y, z), c, e, 4.0)
        p.data.use_shadow = False
    S.point((0, -6.0, 11.0), "#fff2c8", 900.0, 0.5)
