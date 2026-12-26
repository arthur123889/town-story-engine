"""Shared pieces for the memory-town sets (O Gaveteiro): cobbles, crooked houses, lamp posts, moon, wooden rooms.
Camera side is +y in every set."""
import math

import sets as S
from sets import Batch, mat, emit_mat, plane

WALLS = ("#e2b98c", "#9fc0b8", "#d98f7a", "#e8d3ae", "#a9a4cf", "#c9d3a0")
ROOFS = ("#4b4f86", "#7d3a4a", "#3f6a72", "#8f4a34")


def cobbles(rng, x0, x1, y0, y1, tones=("#8d86a0", "#7d7792", "#9a93ab", "#867a8c"), z=0.0):
    F = Batch("mk_cobbles")
    ms = [mat("mks_cob%d" % i, c, 0.95) for i, c in enumerate(tones)]
    for j in range(int((y1 - y0) / 1.7)):
        for i in range(int((x1 - x0) / 2.3)):
            F.box((x0 + (i + 0.5 * (j % 2)) * 2.3, y0 + j * 1.7, z), (2.16, 1.56, 0.08 + 0.08 * rng.random()), rng.choice(ms))
    F.build()


def house(H, rng, x, y, w, h, i, face=1, lit=True, door=None):
    """Crooked town house, front wall at y, facing +y (face 1) or -y (-1), 10 deep."""
    wall, roof = mat("mk_wall%d" % (i % 6), WALLS[i % 6], 0.9), mat("mk_roof%d" % (i % 4), ROOFS[i % 4], 0.85)
    beam, glow, frame = mat("mk_beam", "#3d2a2a", 0.85), emit_mat("mk_win", "#ffc766", 3.2), mat("mk_frame", "#f1e4c8", 0.8)
    dark = mat("mk_dark", "#222a4d", 0.4)
    f = face
    H.box((x, y - f * 5, h / 2), (w, 10, h), wall)
    H.box((x, y - f * 5, 0.5), (w + 0.6, 10.6, 1.0), mat("mk_base", "#6d6880", 0.95))
    H.box((x, y + f * 0.35, h * 0.52), (w + 0.5, 0.9, 0.5), beam)                        # jetty beam
    for a in (-1, 1):
        H.box((x + a * (w / 2 - 0.25), y + f * 0.1, h / 2), (0.5, 0.4, h), beam)
    for k in range(6):                                                                 # stepped gable roof
        H.box((x, y - f * 5, h + 0.5 + k * 1.1), (w + 1.6 - k * (w + 1.0) / 6, 11.4, 1.1), roof)
    for a in (-1, 1):
        for zz, sz in ((h * 0.27 + 0.6, 2.4), (h * 0.76, 2.2)):
            if door is not None and zz < h * 0.5 and a > 0:
                continue
            on = lit and rng.random() < 0.7
            H.box((x + a * w * 0.25, y + f * 0.12, zz), (2.5, 0.3, sz + 0.5), frame)
            H.box((x + a * w * 0.25, y + f * 0.2, zz), (2.0, 0.3, sz), glow if on else dark)
            H.box((x + a * w * 0.25, y + f * 0.34, zz), (0.14, 0.12, sz), frame)
            H.box((x + a * w * 0.25, y + f * 0.34, zz), (2.0, 0.12, 0.14), frame)
            H.box((x + a * w * 0.25, y + f * 0.45, zz - sz / 2 - 0.35), (2.7, 0.7, 0.35), beam)
    dx = x + (w * 0.25 if door is not None else 0)
    H.box((dx, y + f * 0.15, 2.7), (2.9, 0.4, 5.4), frame)
    H.box((dx, y + f * 0.3, 2.55), (2.3, 0.3, 5.0), mat("mk_door%d" % (i % 3), door or ("#7d3a4a", "#3f6a72", "#6b4a2f")[i % 3], 0.6))
    H.box((dx - 0.8, y + f * 0.52, 2.5), (0.22, 0.22, 0.22), emit_mat("mk_knob", "#ffd878", 0.6))


def lamp_post(L, x, y, h=8.5, light=True):
    iron, glow = mat("mk_iron", "#23263d", 0.5), emit_mat("mk_lamp", "#ffcf7a", 7.0)
    L.box((x, y, h / 2), (0.35, 0.35, h), iron)
    L.box((x, y, 0.4), (0.9, 0.9, 0.8), iron)
    L.box((x, y, h + 0.6), (0.85, 0.85, 1.2), glow)
    L.box((x, y, h + 1.35), (1.3, 1.3, 0.3), iron)
    if light:
        S.point((x, y + 0.6, h - 0.4), "#ffb765", 900.0, 0.5)


def moon(x, y, z, r=9.0):
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=r, location=(x, y, z))
    o = bpy.context.object
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.materials.append(emit_mat("mk_moon", "#fff0c4", 1.6))
    o.visible_shadow = False


def room(name, x, y0, h, wallc, trimc, floorc=("#8a5a3a", "#7d5034", "#96653f")):
    """Wooden room: x -x..x, back wall at y0, open toward the camera. Returns (Batch, trim material)."""
    B = Batch(name)
    trim = mat(name + "_trim", trimc, 0.7)
    fl = [mat("%ss_floor%d" % (name, i), c, 0.6) for i, c in enumerate(floorc)]
    for i in range(int(2 * x / 1.5) + 1):
        B.box((-x + 0.75 + i * 1.5, 8, -0.1), (1.42, 44, 0.24), fl[(i * 7) % 3])
    B.box((0, 8, -0.4), (2 * x, 46, 0.3), mat(name + "_gap", "#3a2418", 0.9))
    wall = mat(name + "_wall", wallc, 0.92)
    for sx in (-1, 1):
        B.box((sx * (x + 0.5), 8, h / 2), (1, 44, h), wall)
        B.box((sx * (x - 0.05), 8, 0.6), (0.3, 44, 1.2), trim)
    for y in range(int(y0) + 3, 8, 6):
        B.box((0, y, h - 0.6), (2 * x, 0.9, 1.0), trim)
    B.box((0, -3, h + 0.3), (2 * x + 2, 22, 0.6), mat(name + "_ceil", "#5b3f35", 0.9))
    return B, trim, wall
