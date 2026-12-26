"""memory_alley: a narrow dead end: walls at x -9 / 9, end wall at y -26; the town street closes the other side (y 36)."""
import memory_kit as K
import sets as S
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    plane("ma_ground", -200, -200, 200, 200, -0.05, mat("ma_joint", "#4d4860", 0.95))
    K.cobbles(rng, -10, 10, -26, 34)
    brick = S._brick_mat("ma_brick", "#8a5a66", "#774a58", "#4a3a4e", scale=0.3)
    B = Batch("ma_walls")
    B.box((0, -27, 11), (22, 2, 22), brick)
    for sx in (-1, 1):
        B.box((sx * 10, -6, 11), (2, 42, 22), brick)
        for y in (-18, -8, 2):
            B.box((sx * 8.9, y, 9 + (y % 3)), (0.3, 2.6, 3.0), emit_mat("ma_win", "#ffc766", 2.4) if (y + sx) % 4 else mat("ma_wd", "#222a4d", 0.4))
            B.box((sx * 8.8, y, 7.2 + (y % 3)), (0.7, 3.2, 0.3), mat("ma_sill", "#3d2a2a", 0.85))
    B.build()
    D = Batch("ma_stuff")
    wood, bin_, lid = mat("ma_wood", "#9c6a42", 0.8), mat("ma_bin", "#5f7a78", 0.5), mat("ma_lid", "#84a09c", 0.45)
    for (x, y, z, s) in ((-6.9, -23.6, 1.3, 2.6), (-7.2, -23.8, 3.7, 2.1), (-4.2, -24.2, 1.1, 2.2), (7.2, -12, 1.3, 2.6)):
        D.box((x, y, z), (s, s, s), wood, yaw=9)
        D.box((x, y, z), (s + 0.12, s * 0.25, s + 0.12), mat("ma_wood2", "#7a4f30", 0.8), yaw=9)
    for (x, y) in ((6.4, -23.4), (3.6, -24.0), (-7.4, -9.5)):
        D.cone((x, y, 0), 1.05, 1.2, 3.0, bin_, sides=16)
        D.cone((x, y, 3.0), 1.35, 1.0, 0.35, lid, sides=16)
    rope = mat("ma_rope", "#d8cfc0", 0.9)
    for y, z in ((-14, 15), (-4, 16.5)):
        D.box((0, y, z), (18, 0.08, 0.08), rope)
        for i, c in enumerate(("#e2b98c", "#c9503f", "#9fc0b8", "#f1e4c8", "#7a6db5")):
            D.box((-6 + i * 3, y, z - 1.2), (1.9, 0.1, 2.2), mat("ma_rag%d" % i, c, 0.9))
    D.box((0, -25.7, 12), (0.9, 0.7, 1.3), emit_mat("mk_lamp", "#ffcf7a", 7.0))
    D.build()
    S.point((0, -23.6, 11.5), "#ffb765", 1600.0, 0.5)
    S.point((3, 4, 9), "#ffc79a", 5200.0, 2.0)                                  # warm fill on the faces
    H = Batch("ma_street")
    for i in range(5):
        K.house(H, rng, -26 + i * 13, 36, 12, 15 + (i % 3) * 2, i + 1, face=-1)
    H.build()
