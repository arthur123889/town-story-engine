"""drawer_street: a cobbled street of crooked houses; Teo's house (blue door at x 2.9, front wall y -9) is in the middle.
Long along x (-70..70) for chases. Works in "moonlit" (default) or "storybook" light."""
import memory_kit as K
import sets as S
from sets import Batch, mat, plane


def build(rng, lk):
    plane("ds_ground", -300, -300, 300, 300, -0.05, mat("ds_joint", "#4d4860", 0.95))
    K.cobbles(rng, -72, 72, -8, 44)
    P = Batch("ds_walk")
    P.box((0, -8.2, 0.12), (150, 2.4, 0.4), mat("ds_kerb", "#a59fb5", 0.95))
    P.build()
    H = Batch("ds_houses")
    K.house(H, rng, 0, -9, 11.6, 14, 1, door="#2f6fb5")
    for i, (w, h) in enumerate(((12, 17), (10.5, 13), (13, 16), (11, 14.5), (12, 18), (11, 13))):
        for s in (-1, 1):
            K.house(H, rng, s * (12.2 + i * 12.2), -9 - (i % 2) * 0.8, w, h + (s > 0) * 1.4, i * 2 + (s > 0) + 2)
    for i in range(9):                                                     # taller town behind
        K.house(H, rng, -64 + i * 16, -30, 14, 24 + (i * 5 % 4) * 3, i + 1)
    H.build()
    L = Batch("ds_lamps")
    for x in (-54, -38, -22, -7.6, 7.6, 22, 38, 54):
        K.lamp_post(L, x, -6.6, light=abs(x) < 40)
    L.build()
    if lk["sun"]["color"] == "#9db4ff":                                        # night: warm fill for faces, and the moon
        S.point((3, 15, 9), "#ffc79a", 4200.0, 2.0)
        K.moon(-14, -120, 78, 10)
