"""Articulated toy for motion tests only."""
import bpy,math
def shape(pos,size,color,round=True):
    if round: bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=pos)
    else: bpy.ops.mesh.primitive_cube_add(location=pos)
    obj=bpy.context.object
    obj.scale=size
    if round: bpy.ops.object.shade_smooth()
    mat=bpy.data.materials.new('paint')
    mat.diffuse_color=(*color,1)
    obj.data.materials.append(mat)
    return obj

def build(job):
    ink=(.019,.046,.09)
    teal=(.02,.56,.55)
    amber=(1,.4,.065)
    shape((0,0,-.1),(20,20,.1),(.32,.48,.58),False)
    if job['asset']=='orb':
        ball=shape((0,0,1),(.55,)*3,amber)
        def bounce(t):
            ball.location.z=.55+abs(math.sin(t*math.pi*2))*1.4
            ball.keyframe_insert('location',frame=1+round(t*(job['frames']-1)))
        return bounce
    shape((.97,0,.88),(.54,.52,.055),amber,False)
    for x in (.54,1.4): shape((x,.22,.44),(.05,.2,.44),ink,False)
    shape((1.17,.1,1.32),(.08,.32,.39),ink,False)
    shape((1.08,.1,1.32),(.02,.29,.34),teal,False)
    bpy.ops.object.empty_add()
    root=bpy.context.object
    def part(pos,size,color):
        o=shape(pos,size,color)
        o.parent=root
        return o
    part((0,0,1),(.31,.25,.41),teal)
    part((0,0,1.62),(.43,.39,.4),amber)
    eyes=[part((x,-.35,1.65),(.046,.048,.097),ink) for x in (.02,.24)]
    limbs=[]
    for sign in (-1,1):
        for arm in (False,True):
            bpy.ops.object.empty_add(location=(sign*(.32 if arm else .14),0,1.24 if arm else .77))
            pivot=bpy.context.object
            pivot.parent=root
            length=.27 if arm else .39
            piece=shape((0,0,-length),(.095,.1,length+.025),amber if arm else ink)
            piece.parent=pivot
            limbs.append((pivot,sign,arm))
    if job['action']=='sit':
        shape((0,.12,.46),(.34,.3,.07),ink,False)
        shape((0,.12,.21),(.08,.08,.22),ink,False)
    def pose(t):
        f=1+round(t*(job['frames']-1))
        walk=job['action']=='walk'
        phase=math.sin(4*math.pi*t) if walk else 0
        root.location=(-1.2*(1-t) if walk else 0,0,.055*abs(phase) if walk else -.2*t)
        root.keyframe_insert('location',frame=f)
        for pivot,sign,arm in limbs:
            pivot.rotation_euler.y=sign*phase*(.48 if arm else -.5) if walk else -t*(.65 if arm else 1.5)
            pivot.keyframe_insert('rotation_euler',frame=f)
        for eye in eyes:
            eye.scale.z=.097*(1 if walk else max(.05,min(1,abs(f-round(job['frames']*.8))* .75)))
            eye.keyframe_insert('scale',frame=f)
    return pose
