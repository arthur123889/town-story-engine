"""memory_roofs: a walkway along tiled rooftops under a huge moon (walk line y 0, z 0, x -45..45)."""
import memory_kit as K
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    plane("mr_ground", -300, -300, 300, 300, -22, mat("mr_ground", "#23284a", 0.95))
    R = Batch("mr_roof")
    tones = [mat("mrs_tile%d" % i, c, 0.85) for i, c in enumerate(("#6a5fa8", "#5b5196", "#7a6db5", "#51488a"))]
    for j in range(16):                                                  # tiles: flat ridge, then slopes both ways
        y = -10 + j * 1.35
        z = 0.0 if -2.8 < y < 3.4 else -(abs(y - 0.3) - 3.1) * 0.62
        for i in range(52):
            R.box((-52 + (i + 0.5 * (j % 2)) * 2.05, y, z - 0.25 + 0.05 * rng.random()), (1.95, 1.5, 0.4), rng.choice(tones))
    R.box((0, 0.3, -1.3), (108, 17, 1.6), mat("mr_under", "#3a3560", 0.95))
    brick, cap = mat("mr_brick", "#a5593f", 0.95), mat("mr_cap", "#4a2f3f", 0.9)
    for x, h in ((-37, 5), (-19, 6.5), (3.5, 5.2), (20, 7), (36, 5)):
        R.box((x, -5.0, h / 2 - 1), (2.6, 2.4, h + 2), brick)
        R.box((x, -5.0, h + 0.2), (3.1, 2.9, 0.5), cap)
        R.box((x, -5.0, h + 0.8), (1.0, 1.0, 0.8), cap)
    R.build()
    H = Batch("mr_town")
    for i in range(10):
        K.house(H, rng, -72 + i * 16, -40 - (i % 2) * 8, 14, 4 + (i * 7 % 5) * 2.2, i)
        H.box((-72 + i * 16, -45 - (i % 2) * 8, -11), (14, 10, 22), mat("mk_wall%d" % (i % 6), K.WALLS[i % 6], 0.9))
    H.build()
    K.moon(6, -110, 30, 19)
