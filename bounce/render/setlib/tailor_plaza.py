"""tailor_plaza: an old town square at sunset (saved set; metadata in tailor_plaza.json).

Camera side is +y. A tall plain town hall wall stands at y -16 (x -13..13, 24 high) so a giant shadow can be cast on
it; timber houses line both sides and the far end, with bunting lights over the cobbles.
"""
import math

import sets as S
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    plane("tp_ground", -90, -90, 90, 90, 0.0, mat("tp_joint", "#5c4d44", 0.95))
    F = Batch("tp_flags")                                                       # uneven flagstones
    tones = [mat("tps_flag%d" % i, c, 0.95) for i, c in enumerate(("#c9b093", "#bda488", "#d3bc9f", "#b39c86"))]
    for i in range(-14, 15):
        for j in range(-14, 24):
            F.box((i * 3.1 + (j % 2) * 1.55, j * 2.6, 0.0), (2.96, 2.46, 0.06 + 0.04 * rng.random()), rng.choice(tones))
    F.build()
    plane("tp_grass", -900, -900, 900, 900, -0.12, mat("tp_grass", "#5e8f42", 0.95))
    plaster, beam = mat("tp_hall", "#e8d3ae", 0.9), mat("tp_beam", "#4a2f22", 0.85)
    stone, glow = mat("tp_stone", "#8d8580", 0.95), emit_mat("tp_glow", "#ffcf6a", 4.0)
    B = Batch("tp_hall")
    B.box((0, -20, 12), (26, 8, 24), plaster)                                    # town hall: the big blank wall
    B.box((0, -20, 0.9), (26.8, 8.8, 1.8), stone)
    for sx in (-1, 1):
        B.box((sx * 13, -16.1, 12), (1.0, 0.7, 24), beam)
    for k in range(5):
        B.box((0, -20, 24.6 + k * 1.3), (28 - k * 5, 10 - k * 1.2, 1.3), mat("tp_roof0", "#9c3f33", 0.85))
    B.build()
    H = Batch("tp_houses")
    cols = ("#ecd9b4", "#e2b98c", "#d9c7c0", "#c9d3c0", "#e6c7a0")
    roofs = ("#9c3f33", "#7d3a35", "#5b4a66", "#a8553a")

    def house(x, y, face, w, h, i):
        """Timber house: width w along the street, 9 deep, facing +x (1), -x (-1) or +y (0)."""
        wall, roof = mat("tp_wall%d" % (i % 5), cols[i % 5], 0.9), mat("tp_roof%d" % (i % 4), roofs[i % 4], 0.85)
        ax = (lambda a, d, z, sa, sd, sz, m: H.box((x + a, y + d, z), (sa, sd, sz), m)) if face == 0 else \
             (lambda a, d, z, sa, sd, sz, m: H.box((x + face * d, y + a, z), (sd, sa, sz), m))
        ax(0, 0, h / 2, w, 9, h, wall)
        for z in (0.3, h * 0.48, h - 0.3):
            ax(0, 4.55, z, w + 0.2, 0.35, 0.6, beam)
        for a in (-w / 2, -w / 6, w / 6, w / 2):
            ax(a, 4.55, h / 2, 0.55, 0.3, h, beam)
        for a in (-w / 3, w / 3):
            ax(a, 4.6, h * 0.74, 1.9, 0.2, 2.2, glow if (i + (a > 0)) % 3 else beam)
        ax(0, 4.6, 2.0, 2.2, 0.25, 4.0, beam)
        for k in range(4):
            ax(0, 0, h + 0.6 + k * 1.2, w + 1.4, 10.4 - k * 2.6, 1.2, roof)

    for i, (y, h) in enumerate(((-10, 14), (3, 12), (16, 15), (29, 13))):
        house(-24, y, 1, 12, h, i)
        house(24, y, -1, 12, h + (i % 2) * 1.5, i + 2)
    house(-24, -25, 0, 13, 16, 4)
    house(24, -25, 0, 13, 14, 1)
    H.build()
    L = Batch("tp_lights")
    flags = [mat("tp_flag%d" % i, c, 0.8) for i, c in enumerate(("#d9534f", "#f0ad4e", "#4f8fd9", "#5cb85c"))]
    for j, y in enumerate((-9, 6)):                                              # sagging bunting between the houses
        for i in range(29):
            u = i / 28.0
            x, z = -19 + 38 * u, 19.0 - 3.0 * math.sin(math.pi * u)
            L.box((x, y, z), (1.45, 0.06, 0.06), beam)
            if i % 2:
                L.box((x, y, z - 0.5), (0.7, 0.05, 0.8), flags[(i // 2 + j) % 4])
            elif i % 4 == 0:
                L.box((x, y, z - 0.3), (0.32, 0.32, 0.42), glow)
    for sx in (-1, 1):                                                           # lamp posts by the hall
        L.box((sx * 10.5, -13.2, 3.5), (0.4, 0.4, 7), beam)
        L.box((sx * 10.5, -13.2, 7.4), (1.0, 1.0, 1.2), glow)
    L.build()
