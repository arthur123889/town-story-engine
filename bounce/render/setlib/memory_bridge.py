"""memory_bridge: a stone bridge over a dark canal (deck z 0, x -45..45, y -4..5), low parapets, lanterns, town behind."""
import memory_kit as K
import sets as S
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    plane("mb_water", -300, -300, 300, 300, -7.0, mat("mb_water", "#27407c", 0.12))
    K.cobbles(rng, -48, 48, -4, 6)
    B = Batch("mb_bridge")
    stone, dark = mat("mb_stone", "#8f8aa3", 0.95), mat("mb_dark", "#6d6880", 0.95)
    B.box((0, 0.6, -0.8), (100, 11, 1.4), dark)
    for x in range(-48, 49, 4):
        B.box((x + 1.9, -4.7, 1.2), (3.7, 1.1, 2.4), stone)
        B.box((x + 1.9, 6.0, 0.5), (3.7, 1.0, 1.0), stone)
    B.box((0, -4.7, 2.55), (100, 1.5, 0.35), dark)
    for x in range(-40, 41, 16):
        B.box((x, 0.6, -5), (4, 11.5, 8), stone)
    B.build()
    L = Batch("mb_lamps")
    for x in range(-40, 41, 10):
        K.lamp_post(L, x, -4.9, 7.0, light=abs(x) <= 30)
    L.build()
    H = Batch("mb_town")
    for i in range(11):
        K.house(H, rng, -70 + i * 14, -44, 12.5, 14 + (i * 7 % 5) * 2.2, i)
    H.box((0, -42, -4), (170, 5, 7), dark)
    H.build()
    K.moon(10, -110, 44, 9)
