"""Bug creatures for the cooties story (2026-11-19): chunky Roblox-style bugs built from bevelled parts.

Styles (all face +y at yaw 0, base at z = 0, kid-sized so `scale` sets the size the same way turkeys do):
  beetle      a kid turned into a beetle: green shell, big cartoon eyes      ("beetle:#ef4444" adds a cap in that colour)
  ladybug     red shell with black dots                                       ("ladybug:sash" adds the mayor's sash)
  firefly     dark body, glowing yellow tail, flapping wings (fly it with "z")
  cootie      the small cootie bug that spreads it (green, big eyes); scale 0.3-0.5 for swarms
  queen       the Cootie Queen: crowned, angry face, purple-spotted, big wings; use scale 3.5-4.5
  dog         a friendly brown dog with floppy ears and a red collar (scale 0.8)
  tailor      the shadow tailor ("tailor[:reach|:sew][:red]"); use scale 1.8-2.4
  shade       a loose shadow ("shade[:arms|:wave|:claw]"), flat on the ground; pitch 90 = on a wall
  drawers     the Drawer Keeper ("drawers[:red][:slam|:one|:open]"): lamp head, body of drawers; about 9.5 tall
  photo       a big framed photo ("photo:gone|full|next|back"); drawing = a kid's drawing with a name tag
  memo        one glowing memory ("memo:#ffd36a"); swarm = a cloud of them (animate with scale_keys / z_keys)
  loose       one fallen drawer; note = a glowing music note
  gatekeeper  the maze's stone giant ("gatekeeper[:reach|:wide][:red]"); use scale 3.5-4.5

Wing pivots are empties named "bugwing_L/R"; sets.prop() keyframes their flap along the prop's path.
Used through the turkey/creature system: plan beat "turkeys": [{"id": "q", "style": "queen", "scale": 4, ...}].
"""
import math

import proplib

STYLES = ("beetle", "ladybug", "firefly", "cootie", "queen", "dog", "gatekeeper", "tailor", "shade", "drawers", "photo",
          "drawing", "memo", "swarm", "loose", "note")


def _eyes(k, x0, y, z, r=0.32, angry=False):
    for sx in (-1, 1):
        k.sphere(r, (sx * x0, y, z), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(r * 0.48, (sx * x0 * 0.92, y + r * 0.42, z - r * 0.15), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.14, (sx * x0 * 0.86, y + r * 0.62, z), "#ffffff", rough=0.2)           # catch-light
        if angry:
            k.box((r * 2.2, 0.18, 0.2), (sx * x0, y + 0.05, z + r * 1.25), "#111111", rot=(0, sx * 22, 0), bevel=0.05)


def _legs(k, color, n=3, half_w=1.1, ys=(0.9, 0.0, -0.9), z=0.75, thick=0.22, reach=0.9):
    for sx in (-1, 1):
        for y in ys[:n]:
            k.box((reach, thick, thick), (sx * (half_w + reach / 2 - 0.1), y, z), color, rot=(0, sx * -20, 0), bevel=0.06)
            k.box((thick, thick, z + 0.1), (sx * (half_w + reach - 0.15), y, (z + 0.1) / 2), color, bevel=0.06)


def _antennae(k, x0, y, z, color, tip, length=1.1):
    for sx in (-1, 1):
        k.box((0.1, 0.1, length), (sx * x0, y + 0.25, z + length / 2), color, rot=(-25, sx * 20, 0), bevel=0.03)
        k.sphere(0.16, (sx * (x0 + 0.2), y + 0.55, z + length * 0.95), tip)


def _wings(k, x0, y, z, L, W, color="#dff6ff", emit=0.35, tilt=20):
    """Two wing pivots (bugwing_L / bugwing_R) at the back; each holds a translucent-looking pane + a vein."""
    import bpy
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        w = k.sphere(1.0, (0, 0, 0), color, scale=(L / 2, W / 2, 0.05), emit=emit, rough=0.2)   # oval wing
        v = k.box((L * 0.85, 0.08, 0.07), (0, 0, 0), "#7dd3fc", bevel=0.02)                     # vein
        for o in (w, v):
            o.parent = piv
            o.location = (sx * L / 2, -W * 0.3, 0.0 if o is w else 0.05)
            o.rotation_euler = (0, 0, math.radians(sx * -tilt))


def beetle(k, cap=None, shell="#2fa84f", dots=None):
    dark = "#14532d" if not dots else "#111111"
    k.box((2.3, 3.0, 0.6), (0, -0.1, 0.75), "#1f2937", bevel=0.2)                          # belly
    k.sphere(1.45, (0, -0.25, 1.35), shell, scale=(0.95, 1.2, 0.62), rough=0.25)           # shell
    k.box((0.09, 3.2, 0.12), (0, -0.25, 2.25), dark, rot=(0, 0, 0), bevel=0.02)             # wing-case split
    if dots:
        for (x, y) in ((-0.7, 0.4), (0.7, 0.4), (-0.85, -0.7), (0.85, -0.7), (-0.4, -1.5), (0.4, -1.5), (0, 0.9)):
            k.sphere(0.28, (x, y - 0.25, 2.0 - 0.15 * abs(x)), "#111111", scale=(1, 1, 0.45), rough=0.3)
    k.box((1.5, 1.2, 1.15), (0, 1.7, 1.3), "#1f2937", bevel=0.3)                            # head
    _eyes(k, 0.42, 2.25, 1.55, r=0.3)
    k.box((0.5, 0.1, 0.12), (0, 2.32, 0.95), "#111111", bevel=0.03)                         # mouth
    _antennae(k, 0.35, 1.9, 1.85, "#111111", "#111111")
    _legs(k, "#111111", half_w=1.0, ys=(0.8, -0.1, -1.0), z=0.7)
    if cap:                                                                                 # the kid's cap
        k.box((1.3, 1.2, 0.45), (0, 1.65, 2.05), cap, bevel=0.15)
        k.box((1.2, 0.8, 0.12), (0, 2.4, 1.86), cap, bevel=0.04)


def ladybug(k, sash=False):
    beetle(k, shell="#e11d2e", dots=True)
    if sash:
        k.box((0.35, 0.12, 2.6), (0, 0.5, 1.75), "#facc15", rot=(55, 0, 90), bevel=0.04)


def firefly(k):
    k.box((1.3, 1.4, 1.1), (0, 0.4, 1.5), "#3f2a1d", bevel=0.3)                             # thorax
    k.box((1.15, 1.8, 1.0), (0, -1.1, 1.35), "#fde047", emit=3.0, bevel=0.35)               # glowing tail
    k.box((1.1, 1.0, 1.0), (0, 1.5, 1.6), "#1f2937", bevel=0.3)                             # head
    k.box((1.25, 0.5, 0.25), (0, 1.3, 2.15), "#ef4444", bevel=0.08)                         # red head shield
    _eyes(k, 0.32, 2.0, 1.65, r=0.26)
    _antennae(k, 0.25, 1.6, 2.0, "#111111", "#111111", length=1.0)
    _legs(k, "#111111", half_w=0.6, ys=(0.7, 0.2, -0.3), z=0.85, thick=0.16, reach=0.6)
    _wings(k, 0.35, 0.2, 2.1, 2.3, 1.3)


def cootie(k):
    k.sphere(1.0, (0, -0.1, 1.15), "#5fd13f", scale=(1.0, 1.2, 0.85), rough=0.4)            # round body
    for (x, y, z) in ((-0.55, -0.6, 1.7), (0.6, -0.2, 1.8), (0.0, -1.1, 1.3), (0.7, -0.9, 1.1)):
        k.sphere(0.22, (x, y, z), "#3c9a2a", scale=(1, 1, 0.5), rough=0.4)
    k.sphere(0.75, (0, 1.05, 1.4), "#7ee05a", rough=0.4)                                     # head
    _eyes(k, 0.3, 1.62, 1.55, r=0.3)
    k.box((0.45, 0.1, 0.1), (0, 1.78, 1.05), "#14532d", bevel=0.03)
    _antennae(k, 0.3, 1.05, 2.0, "#14532d", "#a3e635", length=0.9)
    _legs(k, "#14532d", half_w=0.85, ys=(0.6, -0.1, -0.8), z=0.6, thick=0.17, reach=0.7)


def queen(k):
    body, spot, dark = "#4fbf35", "#7c3aed", "#14532d"
    k.sphere(1.3, (0, -1.4, 1.5), body, scale=(1.0, 1.35, 0.8), rough=0.35)                 # abdomen
    k.box((2.1, 1.6, 1.6), (0, 0.4, 1.7), body, bevel=0.4)                                   # thorax
    for (x, y, z) in ((-0.7, -1.2, 2.3), (0.75, -1.8, 2.1), (0.1, -2.5, 1.8), (-0.9, -2.2, 1.3), (0.9, -0.7, 2.2)):
        k.sphere(0.3, (x, y, z), spot, scale=(1, 1, 0.5), rough=0.3)
    k.box((2.0, 1.7, 1.7), (0, 1.75, 2.35), "#5fd13f", bevel=0.45)                           # big head
    _eyes(k, 0.48, 2.6, 2.55, r=0.38, angry=True)
    k.box((1.0, 0.12, 0.2), (0, 2.66, 1.85), "#111111", bevel=0.04)                          # frown
    for sx in (-1, 1):                                                                       # mandibles
        k.box((0.25, 0.8, 0.25), (sx * 0.45, 2.75, 1.55), dark, rot=(0, 0, sx * 25), bevel=0.08)
    gold = "#facc15"
    k.box((1.5, 1.2, 0.3), (0, 1.75, 3.35), gold, bevel=0.08)                                # crown band
    for i, x in enumerate((-0.55, 0.0, 0.55)):
        k.cyl(0.22, 0.6, (x, 1.75 + (0.35 if i == 1 else 0.0), 3.75), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.1, (x, 2.3, 3.4), ("#ef4444", "#3b82f6", "#ef4444")[i])
    _antennae(k, 0.55, 1.75, 3.3, dark, "#a3e635", length=1.3)
    _legs(k, dark, half_w=1.0, ys=(0.9, 0.0, -0.9), z=1.0, thick=0.3, reach=1.2)
    _wings(k, 0.6, -0.2, 2.6, 3.2, 1.8, color="#e9d5ff", emit=0.4, tilt=25)


def dog(k, coat="#c58a50"):
    k.box((1.3, 2.6, 1.2), (0, 0, 1.55), coat, bevel=0.3)                                  # body
    k.box((1.15, 1.1, 1.05), (0, 1.55, 2.35), coat, bevel=0.3)                             # head
    k.box((0.7, 0.7, 0.5), (0, 2.25, 2.15), "#e8c79c", bevel=0.18)                         # snout
    k.sphere(0.16, (0, 2.62, 2.3), "#111111", rough=0.3)                                   # nose
    k.box((0.4, 0.04, 0.12), (0, 2.6, 1.98), "#7f1d1d", bevel=0.03)                        # mouth
    k.box((0.3, 0.15, 0.32), (0, 2.5, 1.8), "#f472b6", bevel=0.08)                         # tongue
    for sx in (-1, 1):
        k.sphere(0.13, (sx * 0.3, 2.1, 2.6), "#111111", rough=0.2)                         # eyes
        k.sphere(0.04, (sx * 0.27, 2.21, 2.65), "#ffffff", rough=0.2)
        k.box((0.3, 0.45, 0.7), (sx * 0.62, 1.4, 2.5), "#7c4a24", rot=(0, sx * -15, 0), bevel=0.1)   # floppy ears
        for y in (0.9, -0.9):
            k.box((0.38, 0.38, 1.0), (sx * 0.4, y, 0.5), coat, bevel=0.1)                  # legs
            k.box((0.42, 0.5, 0.18), (sx * 0.4, y + 0.08, 0.09), "#e8c79c", bevel=0.06)    # paws
    k.box((0.22, 0.9, 0.22), (0, -1.6, 2.2), coat, rot=(-40, 0, 0), bevel=0.08)            # tail
    k.box((1.2, 0.2, 0.25), (0, 1.0, 2.0), "#ef4444", bevel=0.06)                          # collar


def gatekeeper(k, pose="down", red=False):
    """The maze's Gatekeeper (2026-11-20): a hunched stone giant, mossy, heavy brow, glowing eyes (cyan, or red when
    it hunts), a big nose (it sniffs) and arms so long the fists hang by its ankles. Kid-sized like the other
    creatures: about 7.3 tall at scale 1, so scale 3.5-4.5 makes it 26-33 studs (the maze walls are 36).
    pose: "down" (arms hanging), "reach" (both arms straight forward, hands open), "wide" (arms out to the sides,
    wall to wall). Build variants and swap them with show/hide to change pose or eye colour."""
    import bpy
    st, st2, moss = "#a2a6aa", "#b3b6b8", "#4f9a3f"
    eye = "#ff2a2a" if red else "#5ef2ff"
    dark = eye                                                         # cracks glow with the eyes (reads at night)
    for sx in (-1, 1):                                                                    # legs + feet
        k.box((1.2, 1.3, 2.4), (sx * 0.8, -0.1, 1.3), st, rough=0.9, bevel=0.12)
        k.box((1.5, 1.9, 0.6), (sx * 0.8, 0.15, 0.3), st2, rough=0.9, bevel=0.12)
        k.box((0.7, 0.12, 0.07), (sx * 0.8, 0.56, 1.6), dark, emit=2.5, rough=0.9, bevel=0.0)       # knee crack
    k.box((2.9, 1.5, 0.9), (0, -0.1, 2.9), st2, rough=0.9, bevel=0.15)                   # hips
    k.box((3.8, 2.1, 2.9), (0, 0.1, 4.7), st, rot=(10, 0, 0), rough=0.9, bevel=0.2)       # hunched torso
    k.box((1.6, 0.12, 0.08), (0.6, 1.2, 4.2), dark, rot=(10, 0, 20), emit=2.5, rough=0.9, bevel=0.0)    # cracks
    k.box((0.08, 0.12, 1.0), (-0.9, 1.2, 5.2), dark, rot=(10, 12, 0), emit=2.5, rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                    # mossy shoulders
        k.box((1.5, 1.9, 0.5), (sx * 1.6, 0.0, 6.25), moss, rough=0.95, bevel=0.15)
    k.box((2.2, 2.0, 1.8), (0, 0.75, 6.8), st2, rough=0.9, bevel=0.2)                     # head
    k.box((2.4, 0.7, 0.55), (0, 1.75, 7.35), st, rough=0.9, bevel=0.12)                   # heavy brow
    for sx in (-1, 1):
        k.box((0.6, 0.12, 0.3), (sx * 0.5, 1.78, 6.95), eye, emit=9.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((0.55, 0.7, 0.75), (0, 1.95, 6.55), st, rough=0.9, bevel=0.12)                  # big nose
    k.box((1.3, 0.12, 0.14), (0, 1.77, 6.0), "#2b2f36", rough=0.9, bevel=0.0)                  # stone mouth slit
    k.box((1.2, 1.4, 0.4), (0.2, 0.6, 7.85), moss, rough=0.95, bevel=0.12)                # moss on its head
    for sx, nm in ((-1, "L"), (1, "R")):                                                  # long arms on pivots
        piv = bpy.data.objects.new("gk_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.35, 0.2, 6.0)
        parts = [k.box((1.1, 1.1, 2.8), (0, 0, -1.4), st, rough=0.9, bevel=0.12),        # upper arm
                 k.box((1.2, 1.2, 2.6), (0, 0.05, -4.0), st2, rough=0.9, bevel=0.12),     # forearm
                 k.box((1.6, 1.4, 1.3), (0, 0.1, -5.9), st, rough=0.9, bevel=0.15),       # big hand
                 k.box((0.35, 0.4, 0.8), (-0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),  # fingers
                 k.box((0.35, 0.4, 0.8), (0.0, 0.6, -6.75), st2, rough=0.9, bevel=0.06),
                 k.box((0.35, 0.4, 0.8), (0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),
                 k.box((0.6, 0.12, 0.07), (0.1, 0.6, -2.6), dark, emit=2.5, rough=0.9, bevel=0.0)]    # elbow crack
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if pose == "reach":
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 6))
        elif pose == "wide":
            piv.rotation_euler = (math.radians(-15), math.radians(sx * 95), 0)
        else:
            piv.rotation_euler = (math.radians(6), math.radians(sx * 6), 0)


def tailor(k, pose="down", red=False):
    """The Tailor (O Costureiro): a tall, thin creature made of stolen shadows stitched together with glowing thread.
    One button eye that glows (gold, or red when it hunts), one eye that is only a stitched X, a thread-spool hat and
    long arms that end in needle fingers. About 9.5 tall at scale 1.
    pose: "down" (arms hanging), "reach" (both arms forward), "sew" (one hand raised, the other low)."""
    import random
    import bpy
    rng = random.Random(4)
    ink = ("#1b1730", "#241d3f", "#2d2450", "#171326")
    thread = "#ff3b30" if red else "#ffc53d"
    steel, wood = "#d5dbe3", "#8a5a34"

    def stitches(p0, p1, y, n, w=0.2):                   # a seam: a thin line crossed by short threads
        (x0, z0), (x1, z1) = p0, p1
        ang = math.degrees(math.atan2(z1 - z0, x1 - x0))
        ln = math.hypot(x1 - x0, z1 - z0)
        k.box((ln, 0.035, 0.035), ((x0 + x1) / 2, y, (z0 + z1) / 2), thread, rot=(0, -ang, 0), emit=2.6, bevel=0.0)
        for i in range(n):
            u = (i + 0.5) / n
            k.box((0.045, 0.045, w), (x0 + (x1 - x0) * u, y + 0.01, z0 + (z1 - z0) * u), thread,
                  rot=(0, -ang + 18, 0), emit=2.6, bevel=0.0)

    for i in range(15):                                                                  # ragged cloak hem
        a = 2 * math.pi * i / 15
        h = rng.uniform(1.5, 2.7)
        k.cyl(0.03, h, (math.cos(a) * 1.0, math.sin(a) * 0.72, 2.75 - h / 2), ink[i % 4],
              rot=(math.sin(a) * 9, -math.cos(a) * 9, math.degrees(a)), r2=0.36, sides=4, rough=0.95, bevel=0.0)
    for z, w, d, h, r in ((2.9, 2.1, 1.45, 1.1, 2), (3.75, 1.75, 1.25, 1.0, -3), (4.55, 1.5, 1.1, 0.95, 3),
                          (5.35, 1.85, 1.15, 1.0, -2)):                                  # patched body
        k.box((w, d, h), (0, 0, z), ink[int(z) % 4], rot=(0, r, r * 2), rough=0.95, bevel=0.12)
    for x, z, c in ((-0.5, 3.0, "#4a2f6b"), (0.45, 3.9, "#33406e"), (-0.3, 5.3, "#5a2d4f")):   # odd patches
        k.box((0.75, 0.08, 0.7), (x, 0.72 if z < 3.5 else 0.64, z), c, rot=(0, 9, 0), rough=0.95, bevel=0.03)
    stitches((-0.95, 3.38), (0.95, 3.3), 0.76, 9)
    stitches((-0.75, 4.2), (0.75, 4.28), 0.67, 7)
    stitches((0.12, 4.35), (0.2, 5.75), 0.67, 7)
    stitches((-0.85, 4.95), (0.8, 4.88), 0.66, 7)
    k.cyl(0.24, 1.1, (0, 0.05, 6.2), ink[3], rot=(-8, 0, 0), rough=0.95)                  # neck
    k.torus(0.42, 0.13, (0, 0.05, 5.95), "#7c2d3a", rough=0.9)                             # measuring-tape scarf
    k.box((0.3, 0.06, 1.7), (0.42, 0.72, 5.15), "#f2d16b", rot=(4, 5, 0), rough=0.8, bevel=0.01)
    for i in range(7):
        k.box((0.16, 0.03, 0.03), (0.38 + i * 0.014, 0.77, 5.8 - i * 0.22), "#3b2b1a", bevel=0.0)
    k.box((1.55, 1.2, 1.5), (0, 0.2, 7.25), ink[2], rot=(-6, 0, 4), rough=0.95, bevel=0.3)       # sack head
    k.box((0.6, 0.08, 0.6), (-0.42, 0.8, 7.62), "#4a2f6b", rot=(-6, 0, -8), rough=0.95, bevel=0.03)
    k.cyl(0.36, 0.14, (0.36, 0.86, 7.38), thread, rot=(84, 0, 0), rough=0.35, emit=3.2)            # button eye
    k.torus(0.36, 0.055, (0.36, 0.93, 7.38), "#2a1a08", rot=(84, 0, 0), rough=0.4)
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.sphere(0.05, (0.36 + sx * 0.1, 0.95, 7.38 + sz * 0.1), "#1a0f05")
    for r in (45, -45):                                                                   # the other eye: a stitched X
        k.box((0.62, 0.05, 0.07), (-0.38, 0.87, 7.38), thread, rot=(-6, r, 0), emit=2.6, bevel=0.0)
    stitches((-0.55, 6.8), (0.0, 6.7), 0.86, 4, 0.18)                                      # stitched smile
    stitches((0.0, 6.7), (0.55, 6.85), 0.86, 4, 0.18)
    k.cyl(0.85, 0.16, (0.05, 0.1, 8.1), wood, rot=(-6, 6, 0), rough=0.7)                    # hat: a spool of thread
    k.cyl(0.52, 1.0, (0.1, 0.05, 8.65), "#b7791f", rot=(-6, 6, 0), rough=0.6)
    for i in range(6):
        k.torus(0.53, 0.05, (0.06 + i * 0.016, 0.11 - i * 0.017, 8.28 + i * 0.15), thread, rot=(-6, 6, 0), emit=0.9)
    k.cyl(0.7, 0.16, (0.15, 0.0, 9.2), wood, rot=(-6, 6, 0), rough=0.7)
    k.cyl(0.035, 2.3, (0.55, 0.2, 9.0), steel, rot=(0, 38, 0), r2=0.01, rough=0.2, bevel=0.0)    # needle in the hat
    turn = {"down": ((6, 0, -10), (6, 0, 10)), "reach": ((82, 0, -8), (82, 0, 8)),
            "sew": ((24, 0, -16), (28, -128, 0))}[pose]
    for sx, rot, nm in ((-1, turn[0], "L"), (1, turn[1], "R")):                             # long arms on pivots
        piv = bpy.data.objects.new("tl_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 1.0, 0.05, 5.6)
        parts = [k.box((0.5, 0.55, 0.6), (0, 0, -0.05), ink[2], rough=0.95, bevel=0.12),
                 k.cyl(0.17, 1.9, (0, 0, -1.0), ink[1], r2=0.24, sides=8, rough=0.95),
                 k.sphere(0.24, (0, 0, -1.95), "#4a2f6b", rough=0.95),
                 k.cyl(0.14, 1.9, (0, 0.08, -2.9), ink[0], r2=0.2, sides=8, rough=0.95),
                 k.torus(0.2, 0.05, (0, 0, -1.6), thread, emit=2.0),
                 k.torus(0.17, 0.05, (0, 0.08, -3.5), thread, emit=2.0),
                 k.box((0.52, 0.3, 0.45), (0, 0.1, -3.95), ink[2], rough=0.95, bevel=0.1)]
        for i in range(4):                                                                # needle fingers
            fx = (i - 1.5) * 0.15
            parts.append(k.cyl(0.012, 1.35 - abs(i - 1.4) * 0.18, (fx * 1.9, 0.14, -4.75), steel,
                               rot=(0, -fx * 42, 0), r2=0.055, sides=8, rough=0.18, bevel=0.0))
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        piv.rotation_euler = tuple(math.radians(v) for v in rot)


def shade(k, pose="stand", h=0.035, color="#140e26"):
    """A loose shadow: a flat dark person lying on the ground, feet at the origin, head toward +y (5 studs long).
    Pitch 90 stands it up against a wall. pose: stand | arms (raised) | wave | claw (the Tailor's: hat + needles)."""
    def b(w, d, x, y, r=0):
        k.box((w, d, h), (x, y, h / 2), color, rot=(0, 0, r), rough=0.65, bevel=0.0)
    for sx in (-1, 1):
        b(0.92, 2.0, sx * 0.5, 1.0)
    b(1.95, 2.0, 0, 3.0)
    b(1.2, 1.15, 0, 4.6)
    if pose == "claw":
        b(1.7, 0.18, 0, 5.2)
        b(1.0, 0.8, 0, 5.6)
        b(1.4, 0.18, 0, 6.05)
        for sx in (-1, 1):
            b(0.5, 2.3, sx * 1.75, 4.5, -sx * 40)
            b(0.42, 2.2, sx * 2.75, 6.2, -sx * 12)
            b(0.8, 0.6, sx * 2.98, 7.4)
            for i in range(4):
                f = i - 1.5
                k.cyl(0.13, 1.9, (sx * 2.98 + f * 0.42, 8.5, h / 2), color, rot=(-90, 0, -f * 11), r2=0.01, sides=4,
                      rough=0.65, bevel=0.0)
        return
    for sx in (-1, 1):
        up = pose == "arms" or (pose == "wave" and sx > 0)
        b(0.85, 2.0, sx * 1.6, 4.7 if up else 3.0, -sx * 22 if up else sx * 14)


WOODS = ("#b5713a", "#8f5230", "#c98a4b", "#4f7f86", "#a5493d", "#c9a24a", "#6d5a8c", "#7d8f4e")


def _drawer(k, parent, x, z, w, h, d, color, y0, lit, order):
    """A drawer on its own pivot (slides along +y; sets.prop animates pivots named "gvdrawer_*")."""
    import bpy
    piv = bpy.data.objects.new("gvdrawer_%02d" % order, None)
    bpy.context.scene.collection.objects.link(piv)
    piv.parent = parent
    piv.location = (x, y0, z)
    piv["y0"], piv["order"] = y0, order
    parts = [k.box((w, 0.2, h), (0, 0, 0), color, rough=0.6, bevel=0.06),
             k.box((w - 0.34, 0.1, h - 0.3), (0, 0.09, 0), color, rough=0.45, bevel=0.04),
             k.sphere(0.12, (0, 0.24, 0), "#ffd878", rough=0.25),
             k.box((w - 0.2, d, 0.08), (0, -d / 2, -h / 2 + 0.08), "#5a3a26", rough=0.8)]
    for sx in (-1, 1):
        parts.append(k.box((0.08, d, h - 0.2), (sx * (w / 2 - 0.12), -d / 2, 0), "#5a3a26", rough=0.8))
    parts.append(k.box((w - 0.3, d * 0.8, 0.1), (0, -d / 2, h * 0.12), lit, emit=3.0, bevel=0.03))      # glowing inside
    for o in parts:
        loc = o.location.copy()
        o.parent = piv
        o.location = loc


def drawers(k, red=False, mode=""):
    """The Drawer Keeper (O Gaveteiro): a walking chest of mismatched drawers with a lampshade for a head."""
    import bpy
    k.root["gvmode"] = mode
    glow = "#ff3528" if red else "#ffc860"
    dark, brass = "#3a2418", "#d9a441"
    for sx in (-1, 1):                                                                   # turned wooden legs
        for sy in (-1, 1):
            k.cyl(0.14, 1.9, (sx * 1.25, sy * 0.7, 1.0), "#6b3f24", rot=(sy * 5, sx * 7, 0), r2=0.3, sides=10, rough=0.6)
            k.sphere(0.2, (sx * 1.36, sy * 0.78, 0.18), brass, rough=0.3)
    k.box((3.5, 2.0, 0.35), (0, 0, 2.0), dark, bevel=0.08)
    for (x, sx_) in ((-1.68, 0.16), (0, 0.14), (1.68, 0.16)):                              # frame
        k.box((sx_, 1.9, 4.3), (x, 0, 4.2), "#7a4a2a", rough=0.7, bevel=0.03)
    k.box((3.4, 0.15, 4.3), (0, -0.92, 4.2), "#5d3820", rough=0.8, bevel=0.03)
    k.box((3.8, 2.3, 0.35), (0, 0, 6.45), "#8a5530", rough=0.6, bevel=0.1)
    k.box((3.3, 1.7, 0.14), (0, 0, 6.68), dark, bevel=0.04)
    n = 0
    for (z, h) in ((2.75, 1.0), (3.8, 0.95), (4.8, 0.9), (5.75, 0.85)):
        k.box((3.35, 1.7, 0.08), (0, 0, z - h / 2 - 0.03), dark, bevel=0.0)
        for x in (-0.84, 0.84):
            _drawer(k, k.root, x, z, 1.52, h - 0.08, 1.5, WOODS[(n * 3 + 1) % 8], 0.92, glow, n)
            n += 1
    for sx in (-1, 1):                                                                   # arms: chains of little drawers
        piv = bpy.data.objects.new("gvarm", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 1.95, 0.1, 6.0)
        parts = []
        for i, (z, c) in enumerate(((-0.4, 4), (-1.35, 0), (-2.3, 5), (-3.2, 3))):
            parts.append(k.box((0.8 - i * 0.07, 0.8 - i * 0.05, 0.8), (sx * 0.05 * i, i * 0.09, z), WOODS[(c + (sx > 0) * 2) % 8],
                               rot=(0, 0, i * 5), rough=0.6, bevel=0.07))
            parts.append(k.sphere(0.09, (sx * 0.05 * i, 0.46 + i * 0.09, z), "#ffd878", rough=0.25))
        for i in range(3):                                                               # old keys for fingers
            fx = (i - 1) * 0.24
            parts.append(k.cyl(0.05, 0.95, (sx * 0.2 + fx, 0.3, -4.0), brass, rot=(0, -fx * 40, 0), sides=8, rough=0.3))
            parts.append(k.box((0.24, 0.07, 0.1), (sx * 0.2 + fx * 1.4 + 0.08, 0.3, -4.35), brass, rough=0.3, bevel=0.0))
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        up = 78 if red else 10
        piv.rotation_euler = (math.radians(up), 0, math.radians(sx * (6 if red else 0)))
    k.cyl(0.42, 0.25, (0, 0, 6.85), brass, rough=0.3)                                      # lamp: base, neck, bulb, shade
    k.cyl(0.1, 1.0, (0, 0, 7.35), brass, rough=0.3)
    k.sphere(0.45, (0, 0, 8.0), "#fff3d0" if not red else "#ffb0a0", emit=6.0)
    k.cyl(1.5, 1.75, (0, 0, 8.65), "#ff4a38" if red else "#ffcf7a", r2=0.82, sides=28, rough=0.8,
          emit=1.2 if red else 0.75, bevel=0.0)
    k.torus(1.5, 0.07, (0, 0, 7.8), "#7c2d1a", rough=0.7)
    k.torus(0.82, 0.06, (0, 0, 9.5), "#7c2d1a", rough=0.7)
    for i in range(18):                                                                  # fringe
        a = 2 * math.pi * i / 18
        k.box((0.12, 0.12, 0.3), (math.cos(a) * 1.5, math.sin(a) * 1.5, 7.62), "#b5532e", rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                   # shy (or furious) eyes on the shade
        k.sphere(0.22, (sx * 0.45, 1.16, 8.6), "#2a1208", scale=(1, 0.35, 1.35), rough=0.35)
        k.sphere(0.07, (sx * 0.45 + 0.06, 1.25, 8.74), "#ffffff", emit=1.5)
        if red:
            k.box((0.62, 0.12, 0.13), (sx * 0.47, 1.17, 9.0), "#2a1208", rot=(-20, sx * 24, 0), bevel=0.02)
    lamp = bpy.data.lights.new("gvlamp", "POINT")
    lamp.color = (1.0, 0.1, 0.06) if red else (1.0, 0.68, 0.32)
    lamp.energy = 1500.0
    lamp.shadow_soft_size = 0.8
    ob = bpy.data.objects.new("gvlamp", lamp)
    bpy.context.scene.collection.objects.link(ob)
    ob.parent = k.root
    ob.location = (0, 2.4, 7.4)


def _doll(k, x, z, s, shirt, hair, skin="#e8b48c", blank=False, y=0.12):
    """A flat paper person for photos and drawings."""
    c = (lambda v: "#ffffff") if blank else (lambda v: v)
    e = 0.9 if blank else 0.0
    for sx in (-1, 1):
        k.box((0.42 * s, 0.05, 1.0 * s), (x + sx * 0.23 * s, y, z + 0.5 * s), c("#3b4a6b"), emit=e, bevel=0.0)
        k.box((0.4 * s, 0.05, 0.95 * s), (x + sx * 0.7 * s, y, z + 1.52 * s), c(skin), emit=e, bevel=0.0)
    k.box((0.95 * s, 0.05, 1.0 * s), (x, y, z + 1.5 * s), c(shirt), emit=e, bevel=0.0)
    k.box((0.62 * s, 0.05, 0.6 * s), (x, y, z + 2.32 * s), c(skin), emit=e, bevel=0.0)
    k.box((0.78 * s, 0.06, 0.3 * s), (x, y + 0.01, z + 2.68 * s), c(hair), emit=e, bevel=0.0)
    if not blank:
        for sx in (-1, 1):
            k.box((0.07 * s, 0.03, 0.13 * s), (x + sx * 0.14 * s, y + 0.05, z + 2.36 * s), "#111111", bevel=0.0)
        k.box((0.26 * s, 0.03, 0.05 * s), (x, y + 0.05, z + 2.16 * s), "#8a2f2f", bevel=0.0)


def _label(k, body, x, z, size, color, y=0.16):
    import sets_school
    t = sets_school.text(body, (x, y, z), size, color, extrude=0.01)
    t.parent = k.root


def photo(k, kind="gone"):
    """Instant photo, 5 wide x 5.6 tall, facing +y. gone: Teo + a white hole; full: both brothers; next: a second hole."""
    k.box((5.0, 0.12, 5.6), (0, 0, 2.8), "#f6efe2", rough=0.7, bevel=0.04)
    if kind == "back":
        k.box((4.7, 0.05, 5.3), (0, 0.06, 2.8), "#e6d6b8", rough=0.9, bevel=0.0)
        for i in range(5):
            k.box((4.0, 0.03, 0.03), (0, 0.1, 1.2 + i * 0.75), "#c9b48e", bevel=0.0)
        _label(k, "TÉO E", 0.75, 3.1, 0.95, "#2b2f6b")
        for i, w in enumerate((0.5, 0.8, 0.35, 0.6)):                                       # smudged ink
            k.sphere(0.32, (-1.0 - i * 0.28, 0.1, 3.05 + (i % 2) * 0.18), "#8f8aa0", scale=(1.3, 0.08, w), rough=0.9)
        return
    k.box((4.4, 0.05, 3.9), (0, 0.07, 3.25), "#8fd0ee", rough=0.8, bevel=0.0)
    k.box((4.4, 0.05, 1.1), (0, 0.09, 1.85), "#79b85a", rough=0.8, bevel=0.0)
    k.cyl(0.42, 0.05, (1.55, 0.1, 4.65), "#ffe27a", rot=(90, 0, 0), emit=0.6, bevel=0.0)
    xs = (0.95, -0.85) if kind != "next" else (1.4, 0.05)                                    # viewer's left = +x
    _doll(k, xs[0], 1.6, 0.82, "#e8a52a", "#2a1c14", "#c98f62")
    _doll(k, xs[1], 1.6, 0.98, "#e0662a", "#2a1c14", "#c98f62", blank=(kind == "gone"))
    if kind == "next":
        _doll(k, -1.38, 1.6, 0.9, "#ffffff", "#ffffff", blank=True, y=0.14)


def drawing(k):
    """A child's drawing of two brothers holding hands, with a paper tag."""
    k.box((5.4, 0.08, 4.2), (0, 0, 3.3), "#fffaf0", rough=0.9, emit=0.18, bevel=0.02)
    k.box((4.8, 0.03, 0.16), (0, 0.06, 1.75), "#58a83c", bevel=0.0)
    k.cyl(0.5, 0.04, (1.9, 0.06, 4.7), "#ffb61e", rot=(90, 0, 0), bevel=0.0)
    for i in range(8):
        a = math.pi * i / 4
        k.box((0.36, 0.03, 0.07), (1.9 + math.cos(a) * 0.75, 0.06, 4.7 + math.sin(a) * 0.75), "#ffb61e",
              rot=(0, -math.degrees(a), 0), bevel=0.0)
    for x, s, c in ((0.75, 0.8, "#e8a52a"), (-0.75, 1.05, "#e0662a")):                         # crayon people
        z0 = 1.8
        k.torus(0.34 * s, 0.045, (x, 0.07, z0 + 2.15 * s), "#33272a", rot=(90, 0, 0))
        k.box((0.09, 0.03, 1.0 * s), (x, 0.07, z0 + 1.3 * s), c, bevel=0.0)
        for sx in (-1, 1):
            k.box((0.08, 0.03, 0.9 * s), (x + sx * 0.2 * s, 0.07, z0 + 0.42 * s), c, rot=(0, -sx * 26, 0), bevel=0.0)
            k.box((0.75 * s, 0.03, 0.08), (x + sx * 0.36 * s, 0.07, z0 + 1.45 * s), c, rot=(0, sx * 16, 0), bevel=0.0)
            k.box((0.06, 0.03, 0.1), (x + sx * 0.12 * s, 0.09, z0 + 2.22 * s), "#33272a", bevel=0.0)
        k.box((0.22 * s, 0.03, 0.05), (x, 0.09, z0 + 2.0 * s), "#c0392b", bevel=0.0)
    k.sphere(0.2, (-2.1, 0.07, 4.6), "#e0457b", scale=(1.2, 0.1, 1.0))
    k.box((4.9, 0.08, 1.0), (0, 0.3, 0.75), "#e9c98c", rot=(0, 2, 0), rough=0.9, bevel=0.03)      # tag
    k.torus(0.1, 0.03, (2.25, 0.36, 0.75), "#7c2d1a", rot=(90, 0, 0))
    _label(k, "TÉO, MEU IRMÃO", -0.1, 0.75, 0.47, "#5a2a18", y=0.37)


def memo(k, color="#ffd36a"):
    """A memory: a small bright photo floating in a soft ball of light (1 stud wide)."""
    k.box((0.75, 0.08, 0.85), (0, 0, 0.5), "#f3dfae", rot=(0, 8, 0), emit=0.7, bevel=0.03)
    k.box((0.58, 0.1, 0.5), (0, 0.01, 0.56), color, rot=(0, 8, 0), emit=1.1, bevel=0.0)
    for (x, z) in ((-0.6, 0.9), (0.62, 0.2), (0.45, 1.1), (-0.5, 0.05)):
        k.sphere(0.07, (x, 0, z), color, emit=2.5)


def swarm(k):
    """A rising cloud of glowing memories, about 16 wide x 12 tall."""
    import random
    rng = random.Random(3)
    cols = ("#ffd36a", "#ffb347", "#8fe3ff", "#ff9ecb", "#b6f09c")
    for i in range(70):
        u = i / 70.0
        a, rad = u * 6 * math.pi + rng.uniform(-0.4, 0.4), 1.2 + 7.0 * u + rng.uniform(-0.8, 0.8)
        p = (math.cos(a) * rad, math.sin(a) * rad * 0.45, 1.0 + 11.0 * u ** 0.8 + rng.uniform(-0.8, 0.8))
        c = cols[i % 5]
        if i % 3:
            k.sphere(rng.uniform(0.09, 0.17), p, c, emit=2.6)
        else:
            k.box((0.5, 0.07, 0.58), p, "#fff6df", rot=(rng.uniform(-20, 20), rng.uniform(-30, 30), rng.uniform(-40, 40)),
                  emit=0.5, bevel=0.02)
            k.box((0.38, 0.09, 0.36), (p[0], p[1] + 0.01, p[2] + 0.05), c, emit=1.1, bevel=0.0)


def note(k, color="#ffe08a"):
    """A glowing music note, about 1.5 tall (whistling)."""
    k.sphere(0.32, (0, 0, 0.3), color, scale=(1.25, 0.6, 0.9), emit=1.3)
    k.box((0.11, 0.11, 1.35), (-0.32, 0, 0.95), color, emit=1.3, bevel=0.0)
    k.box((0.55, 0.11, 0.2), (-0.56, 0, 1.5), color, rot=(0, -28, 0), emit=1.3, bevel=0.0)


def loose(k, arg=""):
    """A drawer that fell off, lying on the ground with its light still on."""
    c = WOODS[int(arg or 0) % 8]
    k.box((1.6, 1.5, 0.1), (0, 0, 0.1), "#5a3a26", bevel=0.02)
    k.box((1.6, 0.18, 0.95), (0, 0.78, 0.5), c, rough=0.6, bevel=0.06)
    k.sphere(0.12, (0, 0.95, 0.5), "#ffd878", rough=0.25)
    for sx in (-1, 1):
        k.box((0.1, 1.5, 0.8), (sx * 0.76, 0, 0.45), "#6d452b", bevel=0.02)
    k.box((1.6, 0.1, 0.8), (0, -0.72, 0.45), "#6d452b", bevel=0.02)
    k.box((1.3, 1.2, 0.1), (0, 0, 0.4), "#ffc860", emit=2.5, bevel=0.0)


def animate_drawers(root, t0, t_end, fps):
    """Slide the "gvdrawer_*" pivots: slam = rattling in and out, one = drawer 5 opens slowly, open = all burst out."""
    mode = root.get("gvmode", "")
    if not mode:
        return
    for w in [o for o in root.children if o.name.startswith("gvdrawer")]:
        n = w["order"]
        for i in range(int(t_end * fps) + 2):
            t = i / fps - t0
            if mode == "slam":
                v = 0.95 * max(0.0, math.sin(2 * math.pi * 2.6 * t + n * 2.1)) ** 1.5
            elif mode == "one":
                u = min(1.0, max(0.0, (t - 0.15) / 1.2))
                v = 1.15 * u * u * (3 - 2 * u) if n == 5 else 0.0
            else:
                u = min(1.0, max(0.0, (t - n * 0.05) / 0.22))
                v = (0.75 + 0.08 * (n * 5 % 7)) * (1.7 * u - 0.7 * u * u) if u < 1 else 0.75 + 0.08 * (n * 5 % 7)
            w.location.y = w["y0"] + v
            w.keyframe_insert("location", index=1, frame=i + 1)


def build(style_spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
    style, _, arg = str(style_spec).partition(":")
    k = proplib.Kit("bug_" + style)
    if style == "beetle":
        beetle(k, cap=arg or None)
    elif style == "ladybug":
        ladybug(k, sash=(arg == "sash"))
    elif style == "firefly":
        firefly(k)
    elif style == "cootie":
        cootie(k)
    elif style == "queen":
        queen(k)
    elif style == "dog":
        dog(k)
    elif style == "drawers":
        opts = arg.split(":") if arg else []
        drawers(k, red="red" in opts, mode=next((o for o in opts if o in ("slam", "one", "open")), ""))
    elif style == "photo":
        photo(k, arg or "gone")
    elif style == "drawing":
        drawing(k)
    elif style == "memo":
        memo(k, arg or "#ffd36a")
    elif style == "swarm":
        swarm(k)
    elif style == "note":
        note(k, arg or "#ffe08a")
    elif style == "loose":
        loose(k, arg)
    elif style == "shade":
        shade(k, pose=arg or "stand")
    elif style == "tailor":
        opts = arg.split(":") if arg else []
        tailor(k, pose=next((o for o in opts if o in ("down", "reach", "sew")), "down"), red="red" in opts)
    elif style == "gatekeeper":                      # "gatekeeper", "gatekeeper:reach", "gatekeeper:wide:red"
        opts = arg.split(":") if arg else []
        gatekeeper(k, pose=next((o for o in opts if o in ("down", "reach", "wide")), "down"), red="red" in opts)
    else:
        raise ValueError("unknown creature style %r" % style_spec)
    k.root.location = loc
    k.root.rotation_euler = (0, 0, math.radians(yaw))
    k.root.scale = (scale, scale, scale)
    return k.root


def is_bug(style_spec):
    return str(style_spec).partition(":")[0] in STYLES
