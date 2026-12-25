"""giant_town: a town built on the belly of a sleeping stone giant, for aerial shots (saved set; metadata in
giant_town.json).

The giant lies on its back along y: the belly's top is the town's ground (z 0), the head is at the far (-y) end with
its eyes closed, the arms rest at its sides and the land around it is 34 studs lower. For the aerial: a beat
"frames": [{"name": "giant", "pos": [0, -35, -34], "size": [190, 310, 50]}] and a shot
{"on": "prop:giant", "size": "wide", "height": "top"}. Same stone and moss as the Gatekeeper creature.
"""
import math

import maze_kit as M
import sets as S
import sets_school as K
from sets import Batch, mat, plane

LOW = -34.0


def build(rng, lk):
    m = M.materials(lk)
    st, st2 = mat("gt_stone", "#a2a6aa", 0.9), mat("gt_stone2", "#b9bcbe", 0.9)
    moss, dark = mat("gt_moss", "#4f9a3f", 0.95), mat("gt_dark", "#3a3f47", 0.9)
    plane("gt_land", -1500, -1500, 1500, 1500, LOW, m["grass"])
    B = Batch("gt_giant")
    B.box((0, 10, LOW / 2 - 0.5), (124, 150, -LOW - 1), st)                      # torso
    B.box((0, 10, -0.5), (112, 138, 1.0), m["grass"])                            # mossy belly = the town's ground
    B.box((0, -72, -19), (44, 18, 28), st2)                                      # neck
    B.box((0, -116, -14), (84, 76, 40), st2)                                     # head, face up: top at z 6
    B.box((0, -157, -12), (92, 14, 40), moss)                                    # mossy hair
    for sx in (-1, 1):
        B.box((sx * 34, -146, 7), (26, 18, 3), moss)
        B.box((sx * 20, -118, 6.6), (24, 4, 2.5), dark)                          # closed eyes: heavy lid lines
        for k in (-1, 0, 1):
            B.box((sx * 20 + k * 8, -114, 6.6), (2.4, 6, 2), dark)               # lashes
        B.box((sx * 20, -131, 8), (30, 7, 5), st)                                # brow
        B.box((sx * 82, 4, -20), (30, 58, 28), st2)                              # upper arm
        B.box((sx * 84, 58, -21), (28, 52, 26), st)                              # forearm
        B.box((sx * 84, 96, -20), (34, 26, 28), st2)                             # hand
        B.box((sx * 60, -56, -14), (44, 30, 34), moss)                           # shoulder
        B.box((sx * 34, 130, -19), (50, 92, 30), st2)                            # leg
        B.box((sx * 34, 184, -10), (50, 20, 48), st)                             # foot, toes up
    B.box((0, -108, 10), (15, 20, 12), st)                                       # nose
    B.box((0, -89, 6.6), (34, 4, 2.5), dark)                                     # mouth
    B.build()

    G = Batch("gt_ground")
    road = S.concrete_mat("gt_road", "#cdbfa8")
    G.box((0, 0, 0.04), (28, 28, 0.08), road)
    G.box((0, 10, 0.03), (8, 134, 0.06), road)
    G.box((0, 0, 0.03), (108, 8, 0.06), road)
    G.build(shadows=False)
    H = Batch("gt_town")
    spots = [(x, y, 0 if y < 0 else 180, 1.0) for x in (-44, -23, 23, 44) for y in (-42, -20, 22, 44, 64)]
    M.houses(H, m, rng, spots, m["night"])
    leaf, trunk = mat("gt_leaf", "#3f9a3a", 0.85), mat("gt_trunk", "#7a4f2c", 0.8)
    for _ in range(40):
        x, y = rng.uniform(-53, 53), rng.uniform(-55, 75)
        if abs(x) < 16 or abs(y) < 9 or any(abs(x - s[0]) < 10 and abs(y - s[1]) < 9 for s in spots):
            continue
        K._round_tree(H, x, y, rng.uniform(0.8, 1.2), leaf, trunk, rng)
    hill = mat("gt_hill", "#4f9e3a", 0.9)
    for _ in range(18):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(330, 620)
        H.cone((math.cos(a) * r, math.sin(a) * r, LOW), rng.uniform(60, 120), 15, rng.uniform(20, 45), hill, 12)
    H.build()
