"""ghost_station: the midnight train's platform (saved set). Platform top z 0, edge at y -6; the train (prop
ghost_train at y -11, door at x 0) runs along x behind the actors in a sunken track. Built 2026-12-28."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    tile = K.checker_mat("gs_tile", "#5a5788", "#3d3b68", 3.0, rough=0.3)
    plane("gs_platform", -300, -6.0, 300, 200, 0.0, tile)
    plane("gs_track", -300, -60.0, 300, -6.0, -3.2, S._noise_mat("gs_gravel", "#2a2b40", "#3a3b55", scale=18.0, rough=0.95))
    B = Batch("gs")
    stone, stone2, trim = mat("gs_stone", "#46508a", 0.8), mat("gs_stone2", "#36406f", 0.85), mat("gs_trim", "#c99a3a", 0.35)
    iron = mat("gs_iron", "#232a48", 0.45)
    yellow = mat("gs_yellow", "#ffd23f", 0.6)
    B.box((0, -6.1, -1.6), (600, 0.4, 3.2), stone2)
    B.box((0, -7.0 + 0.6, 0.03), (600, 0.8, 0.08), yellow)
    tie = mat("gs_tie", "#4a3626", 0.9)
    for k in range(-60, 61):
        B.box((k * 2.2, -11.0, -3.05), (0.7, 7.0, 0.3), tie)
    rail = mat("gs_rail", "#a9b4d6", 0.25)
    for y in (-13.6, -8.4):
        B.box((0, y, -2.75), (280, 0.3, 0.35), rail)
    # far wall with glowing arches
    glow = emit_mat("gs_arch", "#5b6dff", 0.9)
    moon = emit_mat("gs_arch2", "#8ff5ff", 1.1)
    B.box((0, -24.0, 9.0), (300, 2.0, 25.0), stone2)
    for k in range(-9, 10):
        x = k * 13.0
        B.box((x + 6.5, -22.6, 9.0), (2.4, 1.6, 25.0), stone)
        B.box((x + 6.5, -22.4, 21.0), (3.4, 2.0, 1.2), trim)
        m = moon if k % 3 == 0 else glow
        B.box((x, -22.9, 8.5), (7.0, 0.3, 11.0), m)
        for j, w in enumerate((6.0, 4.4, 2.4)):
            B.box((x, -22.9, 14.4 + j * 0.8), (w, 0.3, 0.8), m)
        for dx in (-1.75, 1.75):
            B.box((x + dx, -22.7, 9.0), (0.3, 0.3, 13.0), iron)
        B.box((x, -22.7, 9.0), (7.0, 0.3, 0.3), iron)
    # iron columns, beams and hanging lamps over the platform
    bulb = emit_mat("gs_bulb", "#ffd98a", 6.0)
    for x in (-46, -31, -16, 16, 31, 46):
        B.box((x, -4.6 + 1.2, 8.0), (0.8, 0.8, 16.0), iron)
        B.box((x, -3.4, 0.6), (1.6, 1.6, 1.2), trim)
        B.box((x, -3.4, 13.8), (5.0, 0.5, 0.5), trim)
        B.box((x, 6.0, 16.4), (0.7, 22.0, 0.8), iron)
        B.box((x, 0.5, 14.6), (0.12, 0.12, 3.0), iron)
        B.box((x, 0.5, 12.9), (1.8, 1.8, 0.4), iron)
        B.box((x, 0.5, 12.5), (1.0, 1.0, 0.6), bulb)
    B.box((0, -3.4, 16.2), (90, 0.8, 0.9), iron)
    # benches and old suitcases left behind
    wood = mat("gs_wood", "#7a4a2b", 0.7)
    bag = [mat("gs_bag%d" % i, c, 0.7) for i, c in enumerate(("#9c3b2e", "#c58a3a", "#3f7d6e", "#6b4aa0"))]
    for x in (-23.5, 23.5, -38, 38):
        B.box((x, -3.2, 1.5), (6.0, 1.6, 0.3), wood)
        B.box((x, -3.9, 2.7), (6.0, 0.25, 1.8), wood)
        for d in (-2.6, 2.6):
            B.box((x + d, -3.2, 0.7), (0.3, 1.4, 1.4), iron)
        bx = x + rng.uniform(-1.5, 1.5)
        B.box((bx, -1.4, 0.8), (2.0, 0.9, 1.6), rng.choice(bag), yaw=rng.uniform(-20, 20))
        B.box((bx, -1.4, 1.75), (0.8, 0.25, 0.3), trim)
    # behind the camera: ticket hall wall (seen only by reverse shots)
    B.box((0, 40.0, 10.0), (300, 2.0, 26.0), stone)
    for k in range(-6, 7):
        B.box((k * 14.0, 38.8, 7.0), (6.0, 0.4, 9.0), bulb if k == 0 else glow)
    # hanging sign
    B.box((0, -2.6, 14.0), (15.0, 0.5, 2.6), mat("gs_sign", "#101735", 0.5))
    B.box((0, -2.7, 14.0), (15.6, 0.4, 3.1), trim)
    for x in (-6, 6):
        B.box((x, -2.6, 15.8), (0.15, 0.15, 1.4), iron)
    B.build()
    K.text("MIDNIGHT STATION", (0, -2.28, 14.0), 1.35, "#9ffcf2", emit=2.2)
    for x in (-31, -16, 16, 31):
        S.point((x, 0.5, 11.6), "#ffcf86", 1700.0, 1.0)
    for (x, y, z, e, c) in ((-8, 13, 8, 1500, "#bcd6ff"), (8, 13, 8, 1500, "#d6c8ff"), (0, 5, 10, 700, "#c9e4ff"), (0, -4.5, 5, 420, "#c8fff6"),
                            (0, -18, 10, 1600, "#5affe8"), (-40, -18, 10, 1200, "#7a6bff"), (40, -18, 10, 1200, "#7a6bff")):
        p = S.point((x, y, z), c, e, 5.0)
        p.data.use_shadow = False
