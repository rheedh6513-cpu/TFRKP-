import os
import bpy,struct,math
from pathlib import Path
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
D=Path.cwd()/'gfx/models/buildings/landmarks/TFRKPHN'
out=Path(os.environ["BABEL_RENDER_DIR"]).resolve()
sc.render.engine='CYCLES'
sc.cycles.samples=10
sc.cycles.max_bounces=3
sc.cycles.use_denoising=False
sc.render.film_transparent=True
sc.render.image_settings.color_mode='RGBA'
sc.render.resolution_percentage=100
sc.render.resolution_x=484
sc.render.resolution_y=864
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.world=bpy.data.worlds.new("Ambient")
sc.world.color=(.30,.34,.39)
def light(pos,energy,col,size):
    bpy.ops.object.light_add(type='AREA',location=pos)
    l=bpy.context.object
    l.data.energy=energy;l.data.color=col;l.data.shape='DISK';l.data.size=size
    l.rotation_euler=(Vector((0,0,18))-l.location).to_track_quat('-Z','Y').to_euler()
light((22,-42,68),36500,(1,.9,.73),34)
light((-30,-15,42),9200,(.58,.77,1),24)
light((-8,28,59),26000,(.65,.77,1),21)
bpy.ops.object.camera_add()
cam=bpy.context.object;sc.camera=cam
cam.data.type='ORTHO';cam.data.ortho_scale=61
cam.data.clip_end=400
cam.location=(45,-85,72)
cam.rotation_euler=(Vector((0,0,23))-cam.location).to_track_quat('-Z','Y').to_euler()
mat=bpy.data.materials.new('Glass and bronze')
mat.use_nodes=True
nodes=mat.node_tree.nodes;links=mat.node_tree.links
bs=nodes.get('Principled BSDF')
bs.inputs['Roughness'].default_value=.58
bs.inputs['Metallic'].default_value=.24
tex=nodes.new('ShaderNodeTexImage')
tex.image=bpy.data.images.load(str(out/'atlas.png'))
links.new(tex.outputs[0],bs.inputs['Base Color'])
links.new(tex.outputs[0],bs.inputs['Emission Color'])
bs.inputs['Emission Strength'].default_value=.05
for stage in (6,5,4,3,2,1):
    b=(D/f'tfrkphn_babel_{stage}.mesh').read_bytes()
    def arr(key,kind='f'):
        token=b'!'+bytes([len(key)])+key.encode()+kind.encode()
        i=b.index(token)+len(token);n=struct.unpack_from('<I',b,i)[0]
        return struct.unpack_from('<'+str(n)+kind,b,i+4)
    p=arr('p');uv=arr('u0');tri=arr('tri','i')
    xyz=[(x-39.375,-z,y) for x,y,z in zip(*[iter(p)]*3)]
    faces=list(zip(*[iter(tri)]*3))
    mesh=bpy.data.meshes.new('Babel')
    mesh.from_pydata(xyz,[],faces)
    mesh.update()
    assert not mesh.validate()
    layer=mesh.uv_layers.new(name='UV')
    for i,loop in enumerate(mesh.loops):
        j=loop.vertex_index*2
        layer.data[i].uv=(uv[j],1-uv[j+1])
    ob=bpy.data.objects.new('Tower',mesh)
    sc.collection.objects.link(ob)
    ob.data.materials.append(mat)
    sc.render.filepath=str(out/f'v{stage}.png')
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(ob,do_unlink=True)
