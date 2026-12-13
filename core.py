"""Metric mesh and procedural surface tools for the Mochi Academy Primary School, Blender 5.2."""
import bpy,os,sys,random,math,mathutils,time
from mathutils import Vector, Matrix
from math import sin,cos,atan2,radians,pi,sqrt
from random import uniform as rf,choice as pick
from pathlib import Path
from contextlib import contextmanager
from array import array
ROOT=Path(__file__).resolve().parent
rng=random.seed(699)
tau=2*pi
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
scene.name='成都墨池书院小学 · 盛安街 699 号'
def rgb(s):
    def lin(x):return ((x+.055)/1.055)**2.4 if x>.04045 else x/12.92
    return tuple(lin(int(s[i:i+2],16)/255) for i in (0,2,4))+(1.,)
def col(name):
    c=bpy.data.collections.get(name)
    if not c:
        c=bpy.data.collections.new(name);scene.collection.children.link(c)
        c.color_tag='COLOR_0'+str(1+((len(scene.collection.children)-1)%8))
    return c
def shader(name,hexcode,rough=.75,metal=0,kind=None,hi=None,joint=None,glow=0):
    mat=bpy.data.materials.new(name)
    base=rgb(hexcode);mat.diffuse_color=base;mat.use_nodes=True
    nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
    def node(k,x,y):
        n=nodes.new('ShaderNode'+k);n.location=(x,y);return n
    p=nodes.get('Principled BSDF');q=p.inputs
    q['Base Color'].default_value=base;q['Roughness'].default_value=rough
    q['Metallic'].default_value=metal
    if glow:q['Emission Color'].default_value=base;q['Emission Strength'].default_value=glow
    if kind=='leaf':
        tr=node('BsdfTranslucent',110,-280);tr.inputs[0].default_value=base
        mix=node('MixShader',340,200);mix.inputs[0].default_value=.29
        link(p.outputs[0],mix.inputs[1]);link(tr.outputs[0],mix.inputs[2])
        out=nodes.get('Material Output');out.location=(580,200);link(mix.outputs[0],out.inputs[0])
    elif kind:
        coord=node('TexCoord',-1340,235).outputs['Object']
        if kind in ['brick','slate','pave','plinth','tile']:
            vert=kind in ['brick','plinth']
            split=node('SeparateXYZ',-1140,220);link(coord,split.inputs[0])
            combine=node('CombineXYZ',-675,280)
            if vert:
                g=node('NewGeometry',-1340,-100)
                s=node('SeparateXYZ',-1140,-50);link(g.outputs['True Normal'],s.inputs[0])
                ab=node('Math',-958,-64);ab.operation='ABSOLUTE';link(s.outputs[0],ab.inputs[0])
                mix=node('Mix',-834,182);mix.data_type='FLOAT'
                link(ab.outputs[0],mix.inputs[0]);link(split.outputs[0],mix.inputs[2]);link(split.outputs[1],mix.inputs[3])
                link(mix.outputs[0],combine.inputs[0]);link(split.outputs[2],combine.inputs[1])
            else:
                link(split.outputs[0],combine.inputs[0]);link(split.outputs[1],combine.inputs[1])
            a,b,gap,off={'brick':(.244,.077,.003,.5),'plinth':(.83,.38,.003,0),
                         'tile':(.63,.42,.003,.5),'pave':(.65,.65,.004,0),'slate':(.24,.205,.003,0)}[kind]
            br=node('TexBrick',-480,375);br.offset=off;br.offset_frequency=2
            link(combine.outputs[0],br.inputs[0])
            br.inputs[1].default_value=base;br.inputs[2].default_value=rgb(hi)
            br.inputs[3].default_value=rgb(joint);br.inputs['Scale'].default_value=1.
            br.inputs['Mortar Size'].default_value=gap;br.inputs['Mortar Smooth'].default_value=.55
            br.inputs['Brick Width'].default_value=a;br.inputs['Row Height'].default_value=b
            ns=node('TexNoise',-510,-50);link(coord,ns.inputs[0]);ns.inputs['Scale'].default_value=1.4
            m=node('MixRGB',-252,360);m.blend_type='MULTIPLY';m.inputs[0].default_value=.36
            link(br.outputs[0],m.inputs[1]);link(ns.outputs[0],m.inputs[2]);link(m.outputs[0],q['Base Color'])
            height=br.outputs[1]
        else:
            ns=node('TexNoise',-680,175);link(coord,ns.inputs[0]);ns.inputs['Scale'].default_value=float(kind)
            ns.inputs['Detail'].default_value=5
            m=node('MixRGB',-380,324);link(ns.outputs[0],m.inputs[0]);m.inputs[1].default_value=base;m.inputs[2].default_value=rgb(hi)
            link(m.outputs[0],q['Base Color']);height=ns.outputs[0]
        bump=node('Bump',-240,-80);bump.inputs['Strength'].default_value=.38
        bump.inputs['Distance'].default_value=.006 if type(kind)==str else min(.035,.2/kind)
        bump.invert=type(kind)==str;link(height,bump.inputs['Height']);link(bump.outputs[0],q['Normal'])
    return mat
B=shader('01  赭红面砖','924D40',.78,0,'brick','723D37','956D5E')
B2=shader('01  深咖面砖','673939',.78,0,'brick','512F30','745051')
C=shader('02  米黄砂岩','E6CFA5',.76,0,3,'F4E2C0')
C2=shader('02  砂岩压线','CCAD83',.68,0,5,'E5CCA3')
W=shader('02  浅色檐口','F6E6C8',.67)
base=shader('03  黑花岗石','242631',.32,.12,'plinth','323641','55555A')
stone=shader('03  花岗岩台阶','AD9F90',.67,0,'tile','C5BBAA','6C625F')
slate=shader('04  青灰瓦','243044',.48,.08,'slate','384253','1C252F')
ridge=shader('04  脊瓦','495668',.45,.15)
felt=shader('04  屋面灰','686968',.86,0,1.8,'99998D')
dark=shader('05  铝合金','243039',.28,.64)
iron=shader('05  黑漆','182526',.41,.52)
alu=shader('05  不锈钢','B5B9B9',.27,.78)
brass=shader('05  铜字','88603C',.27,.85)
glass=[shader('06  Low-E · '+str(i),s,.23,.32,glow=.054) for i,s in enumerate(['284651','28414C','355661','1B343E','466067','243B46'])]
blue=shader('06  天光玻璃','486F7C',.19,.44,glow=.09)
lit=shader('06  磨砂窗','B1B7A9',.35,.27)
ivory=shader('07  白色烤漆','F7F6EF',.5)
yellow=shader('07  路标黄','F4B951')
red=shader('07  朱红','C33A2C',.5)
green=shader('07  绿漆','19604C',.56,.24)
concrete=shader('08  水泥','99968F',.8,0,2,'C1BFB5')
paving=shader('08  浅色广场砖','D9C5AD',.66,0,'pave','CABBA9','887D73')
warm=shader('08  霞红广场砖','CA9886',.67,0,'pave','DBB9A4','8F776D')
edge=shader('08  灰色压边','625D59',.61,0,'pave','7A7064','473F3A')
earth=shader('09  沃土','534336',.88,0,5,'755744')
grass=shader('09  绿地','415529',.89,0,1.9,'748744')
asphalt=shader('08  沥青','34393B',.79,0,24,'66696B')
# Local drawing transform. For a wall the left-to-right coordinate follows its facade,
# positive local y is towards the interior.  World X west, Y south, Z up.
T=(1.,0.,0.,0.,0.)
@contextmanager
def at(x,y,angle=0,z=0):
    global T
    prev=T;c,s,ox,oy,oz=T
    ca,sa=cos(angle),sin(angle)
    T=(c*ca-s*sa,s*ca+c*sa,ox+x*c-y*s,oy+x*s+y*c,oz+z)
    try:yield
    finally:T=prev
class Part:
    def __init__(self,name,group):
        self.name=name;self.group=group;self.v=[];self.f=[];self.mi=[];self.palette={}
    def geo(self,m,verts,faces):
        c,s,x,y,z=T;i=len(self.v)
        if T==(1.,0.,0.,0.,0.):self.v.extend(verts)
        else:self.v.extend((x+c*a-s*b,y+s*a+c*b,z+d) for a,b,d in verts)
        self.f.extend(tuple(i+j for j in face) for face in faces)
        self.mi.extend([self.palette.setdefault(m,len(self.palette))]*len(faces))
    def finish(self,bevel=0,center=True):
        me=bpy.data.meshes.new(self.name)
        me.from_pydata(self.v,[],self.f)
        for m in self.palette:me.materials.append(m)
        me.polygons.foreach_set("material_index",array('i',self.mi));me.update()
        ob=bpy.data.objects.new(self.name,me);col(self.group).objects.link(ob)
        if center and self.v:
            org=Vector(tuple((max(a)+min(a))/2 for a in zip(*self.v)))
            me.transform(Matrix.Translation(-org));ob.location=org
        if bevel:
            mod=ob.modifiers.new('边缘微倒角','BEVEL');mod.width=bevel;mod.segments=2
            mod.limit_method='ANGLE';mod.harden_normals=True
        return ob
@contextmanager
def part(name,group,bevel=0,center=True):
    global cur
    prev=globals().get('cur')
    cur=Part(name,group)
    try:yield cur
    finally:
        if cur.v:cur.obj=cur.finish(bevel,center)
        cur=prev
def face(m,pts):
    cur.geo(m,pts,[tuple(range(len(pts)))])
BOX=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(m,x,y,z,w,d,h):
    a,b=x-w/2,x+w/2;e,f=y-d/2,y+d/2;g,j=z-h/2,z+h/2
    cur.geo(m,[(a,e,g),(b,e,g),(b,f,g),(a,f,g),(a,e,j),(b,e,j),(b,f,j),(a,f,j)],BOX)
def block(m,x0,x1,y0,y1,z0,z1):
    if min(x1-x0,y1-y0,z1-z0)>.00001:box(m,(x0+x1)*.5,(y0+y1)*.5,(z0+z1)*.5,x1-x0,y1-y0,z1-z0)
def prism(m,pts,b,t):
    n=len(pts)
    if sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
    cur.geo(m,[(x,y,z) for z in (b,t) for x,y in pts],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
def rod(m,p,q,r,r2=None,n=8):
    if r2 is None:r2=r
    a,b=Vector(p),Vector(q);v=(b-a).normalized()
    if v.length<1e-6:return
    u=v.orthogonal().normalized();w=v.cross(u)
    circ=[u*cos(i*tau/n)+w*sin(i*tau/n) for i in range(n)]
    cur.geo(m,[tuple(o+t*k) for o,k in [(a,r),(b,r2)] for t in circ],
        [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
def beam(m,p,q,w,d=None):
    if d is None:d=w
    a,b=Vector(p),Vector(q);v=(b-a).normalized()
    if v.length<1e-6:return
    u=Vector((-v.y,v.x,0)).normalized() if abs(v.z)<.999999 else Vector((1,0,0))
    t=v.cross(u)*(.5*d);u*=w*.5
    cur.geo(m,[tuple(pt+delta) for pt in [a,b] for delta in [-u-t,u-t,u+t,t-u]],BOX)
def seg(m,a,b,z,w,h=.014):
    beam(m,(a[0],a[1],z),(b[0],b[1],z),w,h)
def line(m,xy,z,w,h=.014,close=False):
    for a,b in zip(xy,xy[1:]+(xy[:1] if close else [])):seg(m,a,b,z,w,h)
def circle(m,x,y,z,r,w,angle=0,span=tau,n=72):
    line(m,[(x+r*cos(angle+span*i/n),y+r*sin(angle+span*i/n)) for i in range(n+1)],z,w)
def disk(m,x,y,z,r,n=48):
    face(m,[(x+r*cos(i*tau/n),y+r*sin(i*tau/n),z) for i in range(n)])
def sides(x,y,w,d):
    return [(x,y-d/2,0,w),(x+w/2,y,pi/2,d),(x,y+d/2,pi,w),(x-w/2,y,-pi/2,d)]
def frame(m,x,y,w,d,z,h,t):
    for a,b,r,l in sides(x,y,w,d):
        with at(a,b,r):box(m,0,0,z,l+t,t,h)
def row(n,w,center=0):
    return [center+w*((i+.5)/n-.5) for i in range(n)]
def inst(ob,group,x,y,z,s=1,angle=0,name=None):
    o=bpy.data.objects.new(name or ob.name.split('.')[0],ob.data);col(group).objects.link(o)
    c,si,dx,dy,dz=T;o.location=(dx+c*x-si*y,dy+si*x+c*y,z+dz);o.rotation_euler.z=angle+atan2(si,c)
    o.scale=(s,s,s) if type(s)!=tuple else s
    return o

