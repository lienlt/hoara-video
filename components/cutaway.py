"""F03 test rig. Dimensionless travel, independent of the section controller."""
import math


def state(t):
    u = min(1, max(0, (min(t, 1-t) - .08) / .22))
    return 1.95 + .66 * math.cos(6 * math.pi * t), u*u*(3-2*u)


def build(job):
    import bpy
    ops = bpy.ops.mesh
    def cylinder(name, radius, depth, z, color):
        ops.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=(0,0,z))
        part = bpy.context.object
        part.name = name
        mat = bpy.data.materials.new(name)
        mat.diffuse_color = (*color, 1)
        mat.metallic = .28
        mat.roughness = .34
        part.data.materials.append(mat)
        return part

    def bevel(obj):
        edge = obj.modifiers.new("edge", "BEVEL")
        edge.width = .026
        edge.segments = 3
        obj.modifiers.new("normal", "WEIGHTED_NORMAL")

    def subtract(obj, tool):
        tool.hide_render = True
        tool.display_type = "WIRE"
        cut = obj.modifiers.new(tool.name, "BOOLEAN")
        cut.operation = "DIFFERENCE"
        cut.object = tool

    navy, ivory = (.035,.095,.17), (.95,.88,.67)
    shell = cylinder("sleeve", .88, 2.92, 2, (.055,.38,.41))
    subtract(shell, cylinder("bore", .746, 3.3, 2, navy))
    ops.primitive_cube_add(size=2, location=(0,-1.7,2))
    tool = bpy.context.object
    tool.scale = (1.14,.67,1.53)
    subtract(shell, tool)
    bevel(shell)
    for z in (.4,3.6):
        end = cylinder("housing", .97,.27,z,navy)
        if z>2:
            subtract(end, cylinder("guide", .19,.5,z,navy))
        bevel(end)
        trim = cylinder("trim", .98,.055,z,ivory)
        subtract(trim, cylinder("trim bore", .94,.2,z,navy))
        bevel(trim)
    piston = cylinder("slider", .715,.47,0,(1,.43,.045))
    bevel(piston)
    for z in (-.12,.12):
        band = cylinder("seal",.727,.063,z,navy)
        band.parent = piston
        bevel(band)
    rod = cylinder("stem", .15,2.72,1.36,ivory)
    rod.parent = piston
    bevel(rod)
    def animate(t):
        z, reveal = state(t)
        frame = 1 + round(t*(job["frames"]-1))
        piston.location.z = z
        tool.location.y = -1.7 + 1.19*reveal
        for obj in (piston,tool):
            obj.keyframe_insert("location",frame=frame)
    return animate
