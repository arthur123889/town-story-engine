"""tailor_cellar: a torch-lit stone cellar whose walls are covered with pinned shadows (metadata in tailor_cellar.json).

Room x -17..17, back wall y -13, ceiling 17; the camera side (+y) is open.
"""
import math

import sets as S
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    brick = S._brick_mat("tc_brick", "#7d6f7c", "#6c606e", "#3d3542", scale=0.3)
    wood, iron = mat("tc_wood", "#5a3a26", 0.85), mat("tc_iron", "#2b2b33", 0.6)
    ink, pin = mat("tc_ink", "#0d0918", 0.65), emit_mat("tc_pin", "#ffc53d", 2.4)
    plane("tc_floor", -40, -40, 40, 60, 0.0, mat("tc_joint", "#3a3034", 0.95))
    F = Batch("tc_flags")                                                       # uneven flagstones
    tones = [mat("tcs_flag%d" % i, c, 0.95) for i, c in enumerate(("#8a7a78", "#7c6d6d", "#96857f"))]
    for i in range(-6, 7):
        for j in range(-6, 17):
            F.box((i * 3.1 + (j % 2) * 1.55, j * 2.6, 0.0), (2.96, 2.46, 0.06 + 0.04 * rng.random()), rng.choice(tones))
    F.build()
    B = Batch("tc_room")
    B.box((0, -14, 9), (36, 2, 18), brick)
    for sx in (-1, 1):
        B.box((sx * 18, 8, 9), (2, 44, 18), brick)
    B.box((0, 8, 17.6), (38, 46, 1.2), wood)
    for y in (-9, -2, 5, 12, 19):
        B.box((0, y, 16.6), (36, 1.3, 1.3), wood)
    B.build()
    P = Batch("tc_shadows")

    def person(cx, z, s, wall):
        """Flat silhouette on the back wall (0) or a side wall (-1 / 1)."""
        up = rng.random() < 0.45

        def b(a, zz, w, h):
            a, zz, w, h = a * s, z + zz * s, w * s, h * s
            if wall == 0:
                P.box((cx + a, -12.95, zz), (w, 0.08, h), ink)
            else:
                P.box((wall * 16.95, cx + a, zz), (0.08, w, h), ink)
        for q in (-1, 1):
            b(q * 0.5, 1.0, 0.92, 2.0)
            b(q * 1.5, 4.6 if up else 3.0, 0.8, 2.0)
        b(0, 3.0, 2.0, 2.0)
        b(0, 4.6, 1.2, 1.15)
        for q in (-1, 1):                                                        # held by a glowing pin in each hand
            if wall == 0:
                P.box((cx + q * 1.5 * s, -12.85, z + (5.3 if up else 2.3) * s), (0.16, 0.2, 0.16), pin)
            else:
                P.box((wall * 16.85, cx + q * 1.5 * s, z + (5.3 if up else 2.3) * s), (0.2, 0.16, 0.16), pin)

    for row in range(4):
        for i in range(11):
            person(-14.6 + i * 2.92 + rng.uniform(-0.2, 0.2), 0.5 + row * 4.0, 0.62 + rng.uniform(-0.05, 0.05), 0)
        for w in (-1, 1):
            for i in range(9):
                person(-10.5 + i * 2.95, 0.5 + row * 4.0, 0.62 + rng.uniform(-0.05, 0.05), w)
    P.build(shadows=False)
    T = Batch("tc_torches")
    flame = emit_mat("tc_flame", "#ffa030", 9.0)
    for (x, y) in ((-10, -12.2), (10, -12.2), (-16.2, 3), (16.2, 3)):
        T.box((x, y, 7.0), (0.4, 0.4, 2.2), iron)
        T.box((x, y, 8.4), (0.7, 0.7, 1.1), flame)
        T.box((x, y, 9.1), (0.4, 0.4, 0.7), flame)
        S.point((x * 0.93, y * 0.88, 9.0), "#ff9a45", 1500.0, 0.6)
    T.build(shadows=False)
    S.point((0, 13, 10), "#ffb27a", 3200.0, 1.5)                                 # warm fill from the stairs side
