"""Midnight train kit (2026-12-28): the ghost train, its doors, the station clock and the Conductor.
Used by proplib (props ghost_train, train_door, station_clock, seat_plate, dust_cover, letter_*, floor_glow)
and creatures ("conductor[:reach|:point]")."""
import math

BODY, BODY2, TRIM, GLOW, GOLD = "#1d2440", "#2b3560", "#0f1424", "#6ff7ec", "#c99a3a"


def _text(k, s, loc, size, color, rot=(90, 0, 180), emit=0.0):
    import sets_school as K
    t = K.text(s, loc, size, color, rot=tuple(math.radians(a) for a in rot), emit=emit)
    t.parent = k.root
    return t


def _carriage(k, x0, x1, door=None):
    """One carriage along x (platform side = +y). z 0 = platform level. door = x centre of a 4.4-wide opening."""
    h = 11.0
    k.box((x1 - x0, 0.5, h), ((x0 + x1) / 2, -4.3, h / 2), BODY, bevel=0)
    for x in (x0 + 0.25, x1 - 0.25):
        k.box((0.5, 9.0, h), (x, 0, h / 2), BODY, bevel=0)
    k.box((x1 - x0 + 0.6, 9.8, 0.7), ((x0 + x1) / 2, 0, h + 0.2), TRIM, bevel=0.2)
    k.box((x1 - x0 - 2, 6.0, 0.9), ((x0 + x1) / 2, 0, h + 0.9), BODY2, bevel=0.3)
    k.box((x1 - x0, 9.0, 0.8), ((x0 + x1) / 2, 0, -0.5), TRIM, bevel=0)
    spans = [(x0, x1)] if door is None else [(x0, door - 2.2), (door + 2.2, x1)]
    for a, b in spans:
        c, w = (a + b) / 2, b - a
        k.box((w, 0.5, 3.4), (c, 4.3, 1.7), BODY2, bevel=0)
        k.box((w, 0.5, 3.0), (c, 4.3, h - 1.5), BODY, bevel=0)
        k.box((w, 0.62, 0.25), (c, 4.35, 3.5), GOLD, bevel=0.03, rough=0.3)
        k.box((w, 0.62, 0.25), (c, 4.35, 8.1), GOLD, bevel=0.03, rough=0.3)
        k.box((w, 0.12, 4.6), (c, 4.0, 5.8), GLOW, emit=1.5, bevel=0)          # lit windows
        n = max(1, int(w // 4.4))
        for i in range(n + 1):
            k.box((0.7, 0.55, 4.8), (a + w * i / n, 4.3, 5.8), BODY, bevel=0)
        for i in range(n):                                                     # still passengers behind the glass
            px = a + w * (i + 0.5) / n
            k.box((1.8, 0.1, 1.6), (px, 4.12, 4.2), "#0d2a33", bevel=0.05)
            k.box((1.0, 0.12, 1.1), (px, 4.12, 5.6), "#0d2a33", bevel=0.12)
    if door is not None:
        k.box((4.4, 0.5, 2.6), (door, 4.3, h - 1.3), BODY, bevel=0)
        k.box((4.4, 0.1, 8.4), (door, -1.0, 4.2), "#d9fffb", emit=3.0, bevel=0)      # blinding light inside
        k.box((4.4, 5.0, 0.2), (door, 1.6, 0.0), GLOW, emit=1.2, bevel=0)
        for sx in (-1, 1):
            k.box((0.4, 0.8, 8.6), (door + sx * 2.35, 4.4, 4.3), GOLD, rough=0.3, bevel=0.05)
        k.box((5.1, 0.8, 0.4), (door, 4.4, 8.6), GOLD, rough=0.3, bevel=0.05)
    for x in (x0 + 4, x0 + 8, x1 - 8, x1 - 4):
        k.cyl(1.35, 0.7, (x, 3.4, -1.7), "#39415f", rot=(90, 0, 0), rough=0.4)
        k.cyl(0.5, 0.8, (x, 3.5, -1.7), GOLD, rot=(90, 0, 0), rough=0.3)


def ghost_train(k):
    """Engine (front toward +x, with a monster face) and two carriages. Door opening at x 0 on the +y side."""
    _carriage(k, -17.0, 17.0, door=0.0)
    _carriage(k, -53.0, -19.0)
    # engine
    k.box((9.0, 9.0, 11.6), (23.5, 0, 5.8), BODY2, bevel=0.3)                    # cab
    k.box((10.0, 10.0, 0.8), (23.5, 0, 11.9), TRIM, bevel=0.2)
    k.box((4.2, 0.2, 3.4), (23.5, 4.5, 7.4), "#ff7a3c", emit=2.5, bevel=0.1)       # furnace-lit cab window
    k.cyl(4.0, 15.0, (35.0, 0, 4.9), BODY, rot=(0, 90, 0), sides=28, rough=0.35, bevel=0.1)      # boiler
    for x in (30.0, 34.5, 39.0):
        k.cyl(4.12, 0.5, (x, 0, 4.9), GOLD, rot=(0, 90, 0), sides=28, rough=0.3)
    k.cyl(1.0, 4.4, (39.0, 0, 10.4), TRIM, r2=1.7, sides=18)                     # chimney
    k.cyl(1.5, 0.3, (39.0, 0, 12.65), GLOW, emit=3.0, sides=18)
    k.sphere(1.2, (33.0, 0, 9.2), GOLD, rough=0.3)
    k.cyl(3.7, 0.5, (42.7, 0, 4.9), "#141a30", rot=(0, 90, 0), sides=28, rough=0.4)   # the face
    for sy in (-1, 1):
        k.cyl(0.95, 0.4, (43.05, sy * 1.55, 6.2), "#ff3b30", rot=(0, 90, 0), emit=8.0)     # eyes
        k.cyl(0.35, 0.5, (43.15, sy * 1.45, 6.2), "#fff3d6", rot=(0, 90, 0), emit=9.0)
        k.box((0.5, 2.3, 0.5), (43.15, sy * 1.6, 7.45), TRIM, rot=(sy * 20, 0, 0), bevel=0.05)
    k.box((0.4, 4.6, 1.5), (43.0, 0, 3.4), "#3a0a10", emit=1.0, bevel=0.1)                # grin
    for i in range(6):
        k.box((0.5, 0.55, 0.65), (43.1, -1.9 + i * 0.76, 3.85), "#f4ead2", bevel=0.08)
        k.box((0.5, 0.55, 0.65), (43.1, -1.9 + i * 0.76, 2.95), "#f4ead2", bevel=0.08)
    for i in range(7):                                                             # cow-catcher
        k.box((3.6, 0.5, 0.5), (43.6, -3.6 + i * 1.2, -0.7), GOLD, rot=(0, 38, 0), rough=0.35, bevel=0.05)
    for x in (24.0, 29.5, 35.0):
        k.cyl(2.0, 0.8, (x, 3.9, -0.9), "#39415f", rot=(90, 0, 0), rough=0.4)
        k.cyl(0.7, 0.95, (x, 4.0, -0.9), GOLD, rot=(90, 0, 0), rough=0.3)
    k.box((13.0, 0.4, 0.5), (29.5, 4.6, -0.9), GOLD, rough=0.3, bevel=0.05)
    _text(k, "MIDNIGHT", (-9.8, 4.75, 9.6), 1.35, "#ffe2a0", emit=1.6)
    _text(k, "MIDNIGHT", (9.8, 4.75, 9.6), 1.35, "#ffe2a0", emit=1.6)


def train_door(k):
    """One sliding door leaf (2.2 x 8.4), closed: two of them at x -1.1 / +1.1."""
    k.box((2.16, 0.3, 8.4), (0, 0, 4.2), BODY2, bevel=0.05)
    k.box((1.3, 0.34, 3.6), (0, 0.02, 5.6), GLOW, emit=1.5, bevel=0.05)
    k.box((2.0, 0.36, 0.25), (0, 0.02, 3.3), GOLD, rough=0.3, bevel=0.03)
    k.box((0.2, 0.5, 1.4), (0.75, 0.1, 3.0), GOLD, rough=0.3, bevel=0.05)


def station_clock(k):
    """A big street clock on a post, both hands on twelve."""
    k.cyl(0.9, 0.5, (0, 0, 0.25), TRIM)
    k.cyl(0.28, 8.0, (0, 0, 4.0), "#27304f", rough=0.4)
    k.cyl(2.35, 0.8, (0, 0, 9.6), GOLD, rot=(90, 0, 0), sides=32, rough=0.3)
    k.cyl(2.05, 0.9, (0, 0, 9.6), "#fff7df", rot=(90, 0, 0), sides=32, emit=0.9)
    for i in range(12):
        a = math.radians(i * 30)
        big = i % 3 == 0
        k.box((0.2 if big else 0.1, 0.1, 0.5 if big else 0.3), (1.68 * math.sin(a), 0.5, 9.6 + 1.68 * math.cos(a)),
              "#1d2440", rot=(0, i * 30, 0), bevel=0)
    k.box((0.26, 0.1, 1.05), (0.09, 0.52, 10.05), "#c81e2c", bevel=0.02)
    k.box((0.14, 0.1, 1.5), (0.02, 0.58, 10.25), "#111827", bevel=0.02)
    k.cyl(0.2, 0.2, (0, 0.55, 9.6), GOLD, rot=(90, 0, 0))


def seat_plate(k):
    k.box((4.4, 0.2, 1.9), (0, 0, 0.95), GOLD, rough=0.3, bevel=0.08)
    k.box((4.0, 0.24, 1.5), (0, 0.02, 0.95), "#2a1b10", rough=0.5, bevel=0.05)


def dust_cover(k):
    k.box((4.5, 0.16, 2.0), (0, 0, 1.0), "#8f8a80", rough=1.0, bevel=0.06)
    import random
    r = random.Random(3)
    for _ in range(26):
        k.sphere(r.uniform(0.12, 0.34), (r.uniform(-2.0, 2.0), 0.08, r.uniform(0.2, 1.8)),
                 r.choice(("#a39d92", "#7d786f", "#b3ada1")), scale=(1, 0.4, 0.8), rough=1.0)


def letter(ch):
    def fn(k):
        _text(k, ch, (0, 0, 0.7), 1.55, "#fff0b8", emit=3.0)
    return fn


def _cap(k, x, y, z, s=1.0):
    k.box((1.3 * s, 1.2 * s, 0.3 * s), (x, y, z + 0.15 * s), "#8c1020", bevel=0.05)
    k.box((1.5 * s, 1.4 * s, 0.45 * s), (x, y - 0.05, z + 0.5 * s), "#171b2e", bevel=0.12)
    k.box((1.3 * s, 0.7 * s, 0.1), (x, y + 0.8 * s, z + 0.06), "#07080f", bevel=0.03)
    k.box((0.45 * s, 0.08, 0.35 * s), (x, y + 0.68 * s, z + 0.46 * s), "#ffcf5a", emit=1.0, bevel=0.03)


def conductor_cap(k):
    _cap(k, 0, 0, 0, 1.3)


def coat_badge(k):
    """Insert shot: the Conductor's chest filling the frame, with a wide gold name badge (centre z 6)."""
    coat = "#171b2e"
    k.box((11, 0.5, 14), (0, 0, 7), coat, bevel=0.2)
    for sx in (-1, 1):
        k.box((1.5, 0.3, 5.5), (sx * 2.0, 0.35, 11.6), "#8c1020", rot=(0, sx * 24, 0), bevel=0.1)
        for z in (1.2, 3.4):
            k.sphere(0.36, (sx * 1.3, 0.4, z), "#ffcf5a", emit=0.8)
        k.box((0.12, 0.1, 13.6), (sx * 4.3, 0.28, 7), "#c99a3a", bevel=0)
    k.box((5.6, 0.35, 2.7), (0, 0.35, 6.0), GOLD, rough=0.3, bevel=0.25)
    k.box((5.0, 0.3, 2.1), (0, 0.45, 6.0), "#1c1530", rough=0.5, bevel=0.15)
    for sx in (-1, 1):
        k.sphere(0.16, (sx * 2.65, 0.6, 6.0), "#fff0b8", emit=0.5)


def coat_pile(k):
    """The empty coat in a heap, the cap on top, the lantern beside it."""
    coat = "#232a47"
    for (sx, sy, sz, x, y, z, r) in ((4.6, 3.4, 0.5, 0, 0, 0.25, 8), (3.6, 2.6, 0.6, -0.3, 0.1, 0.7, -14), (2.5, 1.9, 0.6, 0.3, 0, 1.2, 20)):
        k.box((sx, sy, sz), (x, y, z), coat, rot=(4, -5, r), bevel=0.2)
    k.box((0.8, 3.0, 0.5), (2.2, 0.9, 0.35), coat, rot=(0, 0, 50), bevel=0.15)
    k.box((0.8, 3.0, 0.5), (-2.2, 0.8, 0.35), coat, rot=(0, 0, -40), bevel=0.15)
    for i in range(5):
        k.sphere(0.17, (-1.2 + i * 0.6, 1.45, 0.75 + 0.1 * (i % 2)), "#ffcf5a", emit=0.8)
    k.box((1.6, 0.25, 0.35), (0.2, 1.1, 1.35), "#8c1020", rot=(0, 10, 12), bevel=0.05)
    _cap(k, 0.2, 0, 1.5, 1.3)
    k.box((0.9, 0.9, 1.2), (3.4, 0.6, 0.6), GLOW, emit=4.0, bevel=0.08)
    k.box((1.1, 1.1, 0.18), (3.4, 0.6, 1.28), GOLD, bevel=0.03)


def dust_bit(k):
    """A small patch of dust hiding one letter."""
    import random
    r = random.Random(5)
    k.box((1.15, 0.16, 1.7), (0, 0, 0.85), "#8f8a80", rough=1.0, bevel=0.2)
    for _ in range(12):
        k.sphere(r.uniform(0.12, 0.28), (r.uniform(-0.55, 0.55), 0.08, r.uniform(0.15, 1.5)),
                 r.choice(("#a39d92", "#7d786f", "#b3ada1")), scale=(1, 0.4, 0.8), rough=1.0)


BUILDERS = dict(ghost_train=ghost_train, train_door=train_door, station_clock=station_clock, seat_plate=seat_plate,
                dust_cover=dust_cover, letter_l=letter("L"), letter_e=letter("E"), letter_o=letter("O"), letter_n=letter("N"),
                letter_s=letter("S"), letter_a=letter("A"), letter_m=letter("M"),
                coat_badge=coat_badge, coat_pile=coat_pile, dust_bit=dust_bit, conductor_cap=conductor_cap)


def conductor(k, pose="down"):
    """The Conductor: about 5.4 tall at scale 1 (use 1.8-2). A long black coat with gold buttons, a tall cap, no
    face: just two pale burning eyes in the dark. pose down | reach (one arm forward) | point."""
    import bpy
    coat, dark = "#171b2e", "#07080f"
    k.box((1.7, 1.1, 2.7), (0, 0, 1.55), coat, bevel=0.1)
    k.box((2.1, 1.35, 0.5), (0, 0, 0.3), coat, bevel=0.1)
    k.box((1.9, 1.05, 1.5), (0, 0, 3.3), coat, bevel=0.14)
    for z in (1.4, 2.0, 2.6, 3.2, 3.7):
        for sx in (-1, 1):
            k.sphere(0.09, (sx * 0.32, 0.56, z), "#ffcf5a", emit=0.8)
    for sx in (-1, 1):
        k.box((0.62, 1.15, 0.2), (sx * 0.95, 0, 4.0), "#c99a3a", rough=0.3, bevel=0.05)        # epaulettes
        k.box((0.35, 0.2, 0.75), (sx * 0.3, 0.5, 3.85), "#8c1020", rot=(0, sx * 20, 0), bevel=0.05)   # red collar
    k.box((0.62, 0.1, 0.34), (0.42, 0.58, 3.45), "#c99a3a", rough=0.4, bevel=0.03)            # dusty name badge
    k.box((0.54, 0.12, 0.26), (0.42, 0.59, 3.45), "#8f8a80", rough=1.0, bevel=0.03)
    k.box((1.15, 1.05, 1.1), (0, 0, 4.6), dark, bevel=0.2)
    for sx in (-1, 1):
        k.box((0.3, 0.1, 0.17), (sx * 0.27, 0.54, 4.65), "#d8fffb", rot=(0, sx * 14, 0), emit=12.0, bevel=0.03)
    k.box((1.3, 1.2, 0.3), (0, 0, 5.15), "#8c1020", bevel=0.05)                              # cap
    k.box((1.5, 1.4, 0.45), (0, -0.05, 5.5), coat, bevel=0.12)
    k.box((1.3, 0.7, 0.1), (0, 0.8, 5.05), dark, rot=(-12, 0, 0), bevel=0.03)
    k.box((0.45, 0.08, 0.35), (0, 0.68, 5.45), "#ffcf5a", emit=1.0, bevel=0.03)
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("cd_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 1.2, 0, 3.8)
        for o in (k.box((0.5, 0.6, 2.4), (0, 0, -1.1), coat, bevel=0.08),
                  k.box((0.56, 0.66, 0.25), (0, 0, -2.2), "#c99a3a", rough=0.3, bevel=0.04),
                  k.box((0.5, 0.6, 0.6), (0, 0, -2.6), "#e9f2f0", bevel=0.1)):
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        r = {"down": (4, sx * 5), "reach": (57 if sx > 0 else 4, sx * 4), "point": (100 if sx > 0 else 4, 0)}[pose]
        piv.rotation_euler = (math.radians(r[0]), math.radians(r[1]), 0)
        if sx < 0 and pose != "x":                                                             # lantern
            L = [k.box((0.55, 0.55, 0.75), (0, 0, -3.5), GLOW, emit=5.0, bevel=0.06),
                 k.box((0.7, 0.7, 0.12), (0, 0, -3.08), "#c99a3a", bevel=0.03),
                 k.box((0.7, 0.7, 0.12), (0, 0, -3.92), "#c99a3a", bevel=0.03)]
            for o in L:
                loc = o.location.copy()
                o.parent = piv
                o.location = loc
