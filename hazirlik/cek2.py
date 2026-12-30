import bpy,sys,numpy as np,os,math
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=os.getcwd()+'/zem.blend');sc=bpy.context.scene
ad,ac,hz,olc,X,Y,S=a[0],math.radians(float(a[1])),float(a[2]),float(a[3]),int(a[4]),int(a[5]),int(a[6]);dx=float(a[7]) if len(a)>7 else 0;eg=float(a[8]) if len(a)>8 else 0
sc.render.engine='CYCLES';c=sc.cycles;c.samples=S;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.max_bounces=10;c.transmission_bounces=8;c.transparent_max_bounces=16;c.caustics_refractive=False;c.caustics_reflective=False
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.62,.72,.86,1);bg.inputs[1].default_value=.22
f=Vector((math.sin(ac),-math.cos(ac),0));r=Vector((math.cos(ac),math.sin(ac),0));t=Vector((0,0,hz))+r*dx
def isik(p,e,s,col):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=s;l.color=col;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(Vector((0,0,1.25))-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
isik(f*3.2-r*2.4+Vector((0,0,3.2)),210,1.6,(1,.95,.88));isik(f*3+r*2.8+Vector((0,0,1.5)),70,2.6,(.72,.86,1));isik(-f*2.6+r*2.0+Vector((0,0,2.8)),260,1.1,(.62,.82,1));isik(-f*2.6-r*2.2+Vector((0,0,2.4)),170,1.,(.75,.88,1))
def duz(v,fc,col):
    me=bpy.data.meshes.new('z');me.from_pydata(v,[],fc);o=bpy.data.objects.new('z',me);m=bpy.data.materials.new('z');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.55;me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));sc.collection.objects.link(o)
n=24;v=[];pr=[(-6,-.106)]+[(1.2+1.4*math.sin(q),-.106+1.4*(1-math.cos(q))) for q in np.linspace(0,math.pi/2,n)]+[(2.6,7)]
for d,z in pr:
    for s in(-9,9):v.append(tuple(-f*d+r*s+Vector((0,0,z))))
sc.render.film_transparent=True
if 0:duz(v,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(pr)-1)],(.20,.23,.28))
cm=bpy.data.cameras.new('c');cm.lens=85;cm.sensor_fit='VERTICAL';cm.sensor_height=24;ds=olc/2/math.tan(math.atan(12/85));o=bpy.data.objects.new('c',cm);o.location=t+f*ds+Vector((0,0,eg*ds));o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
sc.view_settings.view_transform='AgX'
try:sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
sc.render.resolution_x=X;sc.render.resolution_y=Y;sc.render.filepath=os.getcwd()+f'/{ad}.png';bpy.ops.render.render(write_still=True)
