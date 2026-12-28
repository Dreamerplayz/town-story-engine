"""leo_kitchen: Leo's kitchen (saved set). A table behind the actors (y -6) with four chairs facing the camera at
x -6, -2, 2, 6 and plates at the first three only: the chair at x 6 (screen-left end) has none. Built 2026-12-28."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway

CHAIRS = (-6.0, -2.0, 2.0, 6.0)
CLOTH = ("#3b82f6", "#22a06b", "#f59e0b", "#ef4444")


def table(plates=3, y=-6.0):
    T = Batch("lk_table")
    wood, cloth = mat("lk_wood", "#b9783f", 0.5), mat("lk_cloth", "#fff3dc", 0.8)
    T.box((0, y, 2.8), (17.0, 4.6, 0.4), wood)
    T.box((0, y, 3.03), (17.3, 4.9, 0.08), cloth)
    for x in (-7.8, 7.8):
        for d in (-1.8, 1.8):
            T.box((x, y + d, 1.3), (0.5, 0.5, 2.6), wood)
    plate, rim, food = mat("lk_plate", "#ffffff", 0.25), mat("lk_rim", "#3b82f6", 0.3), mat("lk_food", "#f2a93b", 0.6)
    red = mat("lk_food2", "#d9412f", 0.6)
    for i, x in enumerate(CHAIRS):
        c = mat("lk_chair%d" % i, CLOTH[i], 0.6)
        T.box((x, y - 3.9, 1.4), (2.3, 1.9, 0.35), c)
        T.box((x, y - 4.8, 3.6), (2.3, 0.35, 4.2), c)
        for dx in (-0.9, 0.9):
            T.box((x + dx, y - 3.9, 0.7), (0.25, 1.6, 1.4), wood)
        if i < plates:
            T.cone((x, y + 0.6, 3.07), 1.15, 1.15, 0.1, rim, sides=20)
            T.cone((x, y + 0.6, 3.16), 1.0, 1.0, 0.06, plate, sides=20)
            T.cone((x, y + 0.6, 3.22), 0.6, 0.35, 0.45, food, sides=9)
            T.box((x + 0.3, y + 0.9, 3.4), (0.35, 0.35, 0.35), red)
            T.box((x - 1.45, y + 0.6, 3.12), (0.12, 1.1, 0.06), mat("lk_fork", "#cbd5e1", 0.2))
    T.build()


def build(rng, lk, plates=3):
    X0, X1, Y0, Y1, H = -15.0, 15.0, -14.0, 13.0, 11.5
    plane("lk_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, K.checker_mat("lk_tile", "#fdf6e8", "#8fd0c8", 2.4))
    wall, wain, trim = mat("lk_wall", "#ffe3a3", 0.8), mat("lk_wain", "#4fb3a5", 0.6), mat("lk_trim", "#fffaf0", 0.5)
    sky = emit_mat("lk_sky", "#a9e2ff", 1.5)

    def group(name, center, size, p, n, extra=None):
        B = Batch(name)
        B.box((center[0], center[1], 1.8), (size[0], size[1], 3.6), wain)
        B.box((center[0], center[1], 3.7), (size[0] + 0.1, size[1] + 0.2, 0.25), trim)
        B.box((center[0], center[1], 3.7 + (H - 3.7) / 2), (size[0], size[1], H - 3.7), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        for x in (-8.5, 8.5):
            B.box((x, Y0 + 0.3, 7.0), (6.4, 0.2, 5.0), trim)
            B.box((x, Y0 + 0.42, 7.0), (5.8, 0.1, 4.4), sky)
            B.box((x, Y0 + 0.5, 7.0), (0.2, 0.1, 4.4), trim)
            for sx in (-1, 1):
                B.box((x + sx * 3.2, Y0 + 0.6, 7.2), (1.2, 0.3, 5.4), mat("lk_curtain", "#ff8d6b", 0.9))
        fr = [mat("lk_frame", "#8a5a35", 0.5), mat("lk_pic1", "#86d0f5", 0.6), mat("lk_pic2", "#ff9f9f", 0.6), mat("lk_pic3", "#a3e6a1", 0.6)]
        for k, (x, z, w, h) in enumerate(((-2.4, 7.6, 2.2, 2.6), (0.5, 8.0, 2.4, 1.9), (2.9, 7.2, 1.7, 2.3))):
            B.box((x, Y0 + 0.35, z), (w + 0.35, 0.15, h + 0.35), fr[0])
            B.box((x, Y0 + 0.45, z), (w, 0.1, h), fr[k + 1])

    def right(B):
        cab, top = mat("lk_cab", "#5b8def", 0.6), mat("lk_top", "#f3ead8", 0.3)
        B.box((X1 - 1.4, 3, 1.7), (2.8, 15, 3.4), cab)
        B.box((X1 - 1.4, 3, 3.5), (3.0, 15.2, 0.3), top)
        B.box((X1 - 0.9, 3, 8.6), (1.8, 15, 3.0), cab)
        B.box((X1 - 1.4, 7, 3.75), (1.8, 1.6, 1.2), mat("lk_toaster", "#e2e8f0", 0.2))

    def left(B):
        steel = mat("lk_fridge", "#e8eef5", 0.3)
        B.box((X0 + 1.6, -8.5, 4.4), (3.2, 4.0, 8.8), steel)
        B.box((X0 + 3.25, -8.5, 5.4), (0.1, 3.9, 0.15), mat("lk_gap", "#94a3b8", 0.5))
        for i, c in enumerate(("#ef4444", "#facc15", "#22c55e", "#3b82f6")):
            B.box((X0 + 3.28, -9.6 + i * 0.7, 7.0 + 0.3 * (i % 2)), (0.1, 0.4, 0.4), mat("lk_mag%d" % i, c, 0.5))
        B.box((X0 + 1.4, 3, 1.7), (2.8, 13, 3.4), mat("lk_cab2", "#5b8def", 0.6))
        B.box((X0 + 1.4, 3, 3.5), (3.0, 13.2, 0.3), mat("lk_top2", "#f3ead8", 0.3))

    group("lk_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    group("lk_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    group("lk_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0 + 3.4, 0, 0), (1, 0, 0), left)
    group("lk_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1 - 3.0, 0, 0), (-1, 0, 0), right)
    table(plates)
    C = Batch("lk_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), mat("lk_ceil", "#fffaf0", 0.8))
    C.cone((0, -6, H - 1.6), 1.6, 0.5, 1.2, emit_mat("lk_lamp", "#ffe0a8", 3.0), sides=14)
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, -1.0, H - 0.4), (9.0, 9.0), 1300.0, "#fff0d8", shadow=True, square=True)
    K.area_light((0, Y0 + 1.0, 7.0), (24.0, 5.0), 350.0, "#cdeeff", shadow=False, rot=(math.radians(90), 0, 0))
