"""Articulated toy for motion tests only."""

import bpy, math


def shape(pos, size, color, round=True):
    if round:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=pos)
    else:
        bpy.ops.mesh.primitive_cube_add(location=pos)
    obj = bpy.context.object
    obj.scale = size
    if round:
        bpy.ops.object.shade_smooth()
    mat = bpy.data.materials.new("paint")
    mat.diffuse_color = (*color, 1)
    obj.data.materials.append(mat)
    return obj


def build(job):
    if job["asset"] == "sleeve":
        from components.cutaway import build as section
        return section(job)
    ink = (0.019, 0.046, 0.09)
    teal = (0.02, 0.56, 0.55)
    amber = (1, 0.4, 0.065)
    shape((0, 0, -0.1), (100, 100, 0.1), (0.32, 0.48, 0.58), False)
    if job["asset"] == "orb":
        ball = shape((0, 0, 1), (0.55,) * 3, amber)

        def bounce(t):
            ball.location.z = 0.55 + abs(math.sin(t * math.pi * 2)) * 1.4
            ball.keyframe_insert("location", frame=1 + round(t * (job["frames"] - 1)))

        return bounce
    shape((0.97, 0, 0.88), (0.54, 0.52, 0.055), amber, False)
    for x in (0.54, 1.4):
        shape((x, 0.22, 0.44), (0.05, 0.2, 0.44), ink, False)
    shape((1.17, 0.1, 1.32), (0.08, 0.32, 0.39), ink, False)
    shape((1.08, 0.1, 1.32), (0.02, 0.29, 0.34), teal, False)
    bpy.ops.object.empty_add()
    root = bpy.context.object

    def part(pos, size, color):
        o = shape(pos, size, color)
        o.parent = root
        return o

    part((0, 0, 1), (0.31, 0.25, 0.41), teal)
    part((0, 0, 1.62), (0.43, 0.39, 0.4), amber)
    eyes = [part((x, -0.35, 1.65), (0.046, 0.048, 0.097), ink) for x in (0.02, 0.24)]
    limbs = []
    for sign in (-1, 1):
        for arm in (False, True):
            bpy.ops.object.empty_add(
                location=(sign * (0.32 if arm else 0.14), 0, 1.24 if arm else 0.77)
            )
            pivot = bpy.context.object
            pivot.parent = root
            length = 0.27 if arm else 0.39
            piece = shape(
                (0, 0, -length), (0.095, 0.1, length + 0.025), amber if arm else ink
            )
            piece.parent = pivot
            limbs.append((pivot, sign, arm))
    if job["action"] == "sit":
        shape((0, 0.12, 0.46), (0.34, 0.3, 0.07), ink, False)
        shape((0, 0.12, 0.21), (0.08, 0.08, 0.22), ink, False)

    def pose(t):
        f = 1 + round(t * (job["frames"] - 1))
        walk = job["action"] == "walk"
        phase = math.sin(4 * math.pi * t) if walk else 0
        root.location = (
            -1.2 * (1 - t) if walk else 0,
            0,
            0.055 * abs(phase) if walk else -0.2 * t,
        )
        root.keyframe_insert("location", frame=f)
        for pivot, sign, arm in limbs:
            pivot.rotation_euler.y = (
                sign * phase * (0.48 if arm else -0.5)
                if walk
                else -t * (0.65 if arm else 1.5)
            )
            pivot.keyframe_insert("rotation_euler", frame=f)
        for eye in eyes:
            eye.scale.z = 0.097 * (
                1
                if walk
                else max(0.05, min(1, abs(f - round(job["frames"] * 0.8)) * 0.75))
            )
            eye.keyframe_insert("scale", frame=f)

    return pose
