"""Render a single compiled fixture shot in a clean Blender process."""

import bpy, json, sys, math
from mathutils import Vector
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from components.stage import build

source, target = sys.argv[-2:]
job = json.loads(Path(source).read_text())
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = 12 if job["asset"] == "sleeve" else 2
s.cycles.seed = 142
s.cycles.use_animated_seed = False
s.cycles.use_denoising = False
s.cycles.max_bounces = 1
s.render.resolution_x, s.render.resolution_y = job["size"]
s.render.resolution_percentage = 100
s.render.fps = job["fps"]
s.world = bpy.data.worlds.new("Studio")
s.world.color = (0.18, 0.25, 0.36)
bpy.ops.object.light_add(type="AREA", location=(-3, -4, 6))
key = bpy.context.object
key.data.energy = job["light"]
key.data.size = 3
key.data.color = (1.0, 0.82, 0.66)
bpy.ops.object.light_add(type="AREA", location=(2, 2, 4))
rim = bpy.context.object
rim.data.energy = job["light"] * 0.55
rim.data.size = 2.5
rim.data.color = (0.52, 0.78, 1.0)
rim.rotation_euler = (Vector((0, 0, 1)) - rim.location).to_track_quat("-Z", "Y").to_euler()
key.rotation_euler = (
    (Vector((0, 0, 1)) - key.location).to_track_quat("-Z", "Y").to_euler()
)
if job["asset"] == "sleeve":
    bpy.ops.object.light_add(type="AREA", location=(1, -4, 2))
    fill = bpy.context.object
    fill.data.energy = job["light"] * .34
    fill.data.size = 3
    fill.rotation_euler = (Vector((0, 0, 2)) - fill.location).to_track_quat("-Z", "Y").to_euler()
bpy.ops.object.camera_add()
cam = s.camera = bpy.context.object
cam.data.type = "ORTHO"
animate = build(job)
s.frame_end = job["frames"]
for frame in range(1, s.frame_end + 1):
    t = (frame - 1) / (s.frame_end - 1)
    animate(t)
    a, b = job["camera"]
    x, z, scale = [p + (q - p) * t * t * (3 - 2 * t) for p, q in zip(a, b)]
    cam.location = (x + 4, -40, z + 4)
    cam.rotation_euler = Vector((-1, 10, -1)).to_track_quat("-Z", "Y").to_euler()
    cam.data.ortho_scale = scale
    cam.keyframe_insert("location", frame=frame)
    cam.data.keyframe_insert("ortho_scale", frame=frame)
s.render.filepath = target + "/"
bpy.ops.render.render(animation=True)
