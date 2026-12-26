"""memory_home: Teo's one-room home at night: bed on the left (x 10), table with three plates (x -3, y -4), doorway in the
back wall at x -11..-6 (open: put a "porta" box there when it is closed), window over the table."""
import memory_kit as K
import sets as S
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    B, trim, wall = K.room("hm", 15, -12, 14, "#4f7f86", "#6b4430")
    # back wall with a doorway x -11..-6 (9 high) and a window x -2.5..2.5, z 6..10
    for (x0, x1, z0, z1) in ((-16, -11, 0, 14), (-11, -6, 9.4, 14), (-6, -2.5, 0, 14), (-2.5, 2.5, 0, 6), (-2.5, 2.5, 10, 14), (2.5, 16, 0, 14)):
        B.box(((x0 + x1) / 2, -12.5, (z0 + z1) / 2), (x1 - x0, 1, z1 - z0), wall)
    for x in (-11.2, -5.8):
        B.box((x, -12.1, 4.8), (0.5, 1.6, 9.6), trim)
    B.box((-8.5, -12.1, 9.6), (5.9, 1.6, 0.5), trim)
    for (x, z, w, h) in ((0, 5.9, 5.8, 0.4), (0, 10.1, 5.8, 0.4), (-2.6, 8, 0.4, 4.4), (2.6, 8, 0.4, 4.4), (0, 8, 0.2, 4), (0, 8, 5, 0.2)):
        B.box((x, -12.0, z), (w, 0.6, h), trim)
    cur = mat("hm_curtain", "#d98f3a", 0.9)
    for sx in (-1, 1):
        B.box((sx * 3.3, -11.7, 7.9), (1.5, 0.3, 5.2), cur)
    B.build()
    F = Batch("hm_furniture")
    wood, cloth, white = mat("hm_wood", "#9c623a", 0.6), mat("hm_cloth", "#e8dcc0", 0.9), mat("hm_white", "#f8f6f0", 0.4)
    F.box((-3, -4, 2.75), (8.6, 4.4, 0.35), wood)                                # table
    F.box((-3, -4, 2.96), (5.0, 4.5, 0.1), cloth)
    for sx in (-1, 1):
        for sy in (-1, 1):
            F.box((-3 + sx * 3.9, -4 + sy * 1.8, 1.3), (0.45, 0.45, 2.7), wood)
    for i, x in enumerate((-5.8, -3, -0.2)):                                      # three plates, three chairs behind
        F.cone((x, -3.4, 3.06), 0.85, 0.95, 0.12, white, sides=20)
        F.cone((x, -3.4, 3.16), 0.55, 0.6, 0.08, mat("hm_blue", "#5b8fd0", 0.4), sides=20)
        F.box((x, -7.6, 1.5), (1.9, 1.7, 0.3), wood)
        F.box((x, -8.4, 3.0), (1.9, 0.3, 3.2), mat("hm_chair%d" % i, ("#c9503f", "#d9a441", "#4f8f5f")[i], 0.7))
        for sx in (-1, 1):
            F.box((x + sx * 0.8, -7.0, 0.7), (0.25, 0.25, 1.4), wood)
    F.box((10.5, -6, 1.5), (6.4, 10, 0.6), wood)                                  # bed (raised: things fit under it)
    F.box((10.5, -6, 2.1), (6.0, 9.6, 0.8), white)
    F.box((10.5, -4.6, 2.45), (6.3, 7.0, 0.6), mat("hm_quilt", "#c9503f", 0.95))
    F.box((10.5, -9.6, 2.8), (4.4, 1.8, 0.8), white)
    F.box((10.5, -11.2, 3), (6.6, 0.5, 5), wood)
    for sx in (-1, 1):
        for y in (-10.6, -1.3):
            F.box((10.5 + sx * 3.0, y, 0.7), (0.5, 0.5, 1.4), wood)
    F.box((1.5, 3, 0.06), (13, 8, 0.12), mat("hm_rug", "#8f3f55", 0.98))
    F.box((1.5, 3, 0.09), (11.4, 6.6, 0.12), mat("hm_rug2", "#d9a45a", 0.98))
    F.box((5.0, -11.3, 2.2), (2.6, 1.6, 4.4), wood)                                # cupboard + lamp
    F.box((5.0, -11.2, 4.9), (0.9, 0.9, 1.0), emit_mat("hm_lamp", "#ffd08a", 7.0))
    F.box((-3, -4, 11.0), (0.08, 0.08, 6), trim)
    F.box((-3, -4, 8.0), (2.2, 2.2, 0.7), mat("hm_shade", "#c9503f", 0.7))
    F.box((-3, -4, 7.6), (0.9, 0.9, 0.5), emit_mat("hm_bulb", "#ffe0a0", 9.0))
    F.build()
    S.point((5, -9.6, 6.2), "#ffb871", 900.0, 0.5)
    S.point((-3, -4, 7.0), "#ffc27a", 1300.0, 0.6)
    S.point((0, 14, 9), "#ffd2a0", 2500.0, 1.5)
    plane("hm_out", -200, -200, 200, -13.2, -0.1, mat("hm_outg", "#3a3f66", 0.95))       # the street outside
    O = Batch("hm_outside")
    for i in range(5):
        K.house(O, rng, -30 + i * 14, -46, 12, 15 + (i % 3) * 2, i + 1)
    O.build()
    S.point((-8.5, -19, 9), "#7f95ff", 1200.0, 2.0)
