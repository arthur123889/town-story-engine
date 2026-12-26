"""memory_shop: Dona Celeste's shop, where people pay with memories: counter (y -3) and shelves of glowing jars."""
import memory_kit as K
import sets as S
import sets_school
from sets import Batch, mat, emit_mat


def build(rng, lk):
    B, trim, wall = K.room("sh", 15, -12, 15, "#6b4a72", "#4a2f3f")
    B.box((0, -12.5, 7.5), (32, 1, 15), wall)
    wood, top, brass = mat("sh_wood", "#8a5235", 0.6), mat("sh_top", "#c98a4b", 0.4), mat("sh_brass", "#d9a441", 0.3)
    B.box((0, -3, 1.55), (13, 2.4, 3.1), wood)
    B.box((0, -3, 3.2), (13.6, 3.0, 0.3), top)
    for i in range(6):
        B.box((-5.3 + i * 2.12, -1.75, 1.6), (1.8, 0.16, 2.3), mat("sh_panel", "#a5683f", 0.55))
        B.box((-5.3 + i * 2.12, -1.62, 1.6), (0.3, 0.2, 0.3), brass)
    B.box((4.9, -3, 3.9), (1.9, 1.5, 1.2), brass)                              # old till
    B.box((4.9, -2.7, 4.8), (1.5, 0.5, 0.8), wood)
    B.build()
    J = Batch("sh_jars")
    cols = ("#ffd36a", "#ffb347", "#8fe3ff", "#ff9ecb", "#b6f09c", "#c6a4ff")
    glow = [emit_mat("sh_glow%d" % i, c, 1.35) for i, c in enumerate(cols)]
    lid, glass = mat("sh_lid", "#5a3a26", 0.6), mat("sh_glass", "#dfeaf2", 0.15)
    for r in range(5):
        z = 1.2 + r * 2.35
        J.box((0, -11.2, z), (27, 1.9, 0.25), wood)
        for i in range(17):
            x = -12.4 + i * 1.55 + rng.uniform(-0.15, 0.15)
            h = rng.uniform(0.95, 1.35)
            J.box((x, -11.2, z + 0.2 + h / 2), (0.85, 0.85, h), glow[rng.randrange(6)] if rng.random() < 0.78 else glass)
            J.box((x, -11.2, z + 0.3 + h), (0.7, 0.7, 0.22), lid)
    for x in (-13.6, -4.6, 4.6, 13.6):
        J.box((x, -11.2, 6.6), (0.35, 2.1, 13.2), wood)
    for x in (-9, 0, 9):                                                       # hanging bulbs
        J.box((x, 1, 12.4), (0.08, 0.08, 4.0), lid)
        J.box((x, 1, 10.2), (0.6, 0.6, 0.8), emit_mat("sh_bulb", "#ffd890", 8.0))
        S.point((x, 2, 9.4), "#ffb871", 1500.0, 0.6)
    J.box((0, -10.0, 12.9), (13, 0.3, 1.7), wood)
    J.build(shadows=False)
    sets_school.text("LEMBRANÇAS", (0, -9.8, 12.9), 1.25, "#ffe0a0", emit=2.2)
    S.point((0, 14, 9), "#ffd2a0", 2600.0, 1.5)
    S.point((0, -8, 6), "#ffc27a", 700.0, 1.0)
