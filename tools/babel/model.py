"""Build the six Daejeon research landmark meshes from scratch. Run with python -B."""
from pathlib import Path
import sys
import math
import struct
import numpy as np


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/trainfx'))
from kit import Mesh, write_mesh

DEST = ROOT / 'gfx/models/buildings/landmarks/TFRKPHN'
PREFIX = 'tfrkphn_babel'
# Keep the same 6.3 map-unit separation from Hanbit; match the NEATT scale.
OFFSET = 39.375
ATLAS = 'tfrkphn_lm_atlas'
# Each cell in the shared Korean landmark atlas is 32 x 32.
# NEATT glass (228,231,233) and mullions (237,242), Sejong stone (290,293),
# landscaping (259), and Hanbit concrete (309,312). Keep a margin for mipmaps.
TILES = dict(pearl=309, steel=242, shadow=274, stone=290, gold=241,
             copper=237, ice=375, hot=349, pool=259, roof=293,
             white=237, red=56, glass=228, awake=231, lab=233, louver=47)
UV = {key: (32*(i%32)+2,32*(i//32)+2,32*(i%32)+30,32*(i//32)+30)
      for key,i in TILES.items()}

def model(stage):
    m=Mesh()
    lit='ice' if stage==6 else 'white'
    def box(x,z,y,w,d,h,side,top=None):
        m.box(x-w/2,x+w/2,y,y+h,z-d/2,z+d/2,UV[side],top=UV[top or side])
    def beam(a,b,r,mat):
        # Rectangular steel section between two points.
        p,q=np.array(a,float),np.array(b,float)
        axis=q-p
        u=np.cross(axis,[1,0,0] if abs(axis[2])>.1 else [0,0,1])
        u=u/np.linalg.norm(u)*r
        v=np.cross(axis,u); v=v/np.linalg.norm(v)*r
        sides=[u,v,-u,-v,u]
        for a1,a2 in zip(sides,sides[1:]):
            m.quad([p+a1,p+a2,q+a2,q+a1],UV[mat],a1+a2)
    def tree(x,z,h):
        box(x,z,.22,.13,.13,h*.45,'copper')
        for y,r,R,dy in [(.18,.365,.2,.36),(.45,.285,.04,.55)]:
            for j in range(6):
                a=j*math.pi/3
                def pt(theta,rad,level):
                    return (x+rad*h*math.cos(theta),.22+level*h,z+rad*h*math.sin(theta))
                t=a+math.pi/3
                m.quad([pt(a,r,y),pt(t,r,y),pt(t,R,y+dy),pt(a,R,y+dy)],UV['pool'],
                       (math.cos(a+.5),0,math.sin(a+.5)))
    # Daejeon campus. Front road, an offset operations wing and long server halls.
    box(0,0,-.08,21,15.8,.28,'stone','stone')
    box(0,6.3,.2,20.8,2.6,.04,'roof')
    for i in range(11):
        box(i*1.8-9,6.32,.24,.95,.059,.015,'pearl')
    for i in range(6):
        box(1.5,5.49+.31*i,.24,1.2,.14,.02,'pearl')
    for s in [-1,1]:
        for i in range(4):
            tree(s*(5.1+1.35*i),7.25,1.8+.22*((i+2)%3))
        for i in range(3):
            tree(s*9.95,1+i*1.38,1.65+.24*i)
        box(s*5,4.83,.2,8.2,.25,.25,'pearl','pool')
    for i,(x,z,mat) in enumerate([(-5,5.65,'white'),(-7,5.65,'steel'),(7,6.9,'red')]):
        box(x,z,.24,1.0,.45,.24,mat)
        box(x,z,.48,.62,.4,.17,'shadow',mat)
    for side in [-1,1]:
        for i in range(3):
            x=side*(3.5+i*2.74)
            box(x,4.88,.22,.052,.052,1.76,'steel')
            box(x,4.88,1.98,.29,.12,.12,'white')
    # Raised louvered data center, two chiller banks and perimeter parapets.
    box(0,-5.15,.2,19.1,4.7,3.4,'louver','steel')
    box(0,-5.15,3.6,19.4,4.9,.24,'pearl','roof')
    for x in (-8,-5.3,-2.65,0,2.65,5.3,8):
        box(x,-5.18,3.84,2.14,3.62,.44,'steel','stone')
        for z in (-6,-4.36):
            box(x,z,4.28,1.58,1.31,.22,'shadow','louver')
        box(x,-2.77,.2,.24,.22,3.5,'pearl')
    for x in [-7.65,7.65]:
        box(x,.2,.2,3.72,6,2.45,'lab','steel')
        box(x,.2,2.65,3.93,6.3,.23,'pearl','roof')
        for j in (-1.7,.2,2.1):
            box(x,j,2.88,2.95,1.35,.36,'louver','steel')
            box(x,j,3.24,2.4,.77,.14,'steel','louver')
        box(x,3.25,.2,4,.25,.52,'stone')
    box(0,.36,.2,11.74,7.82,2.32,'lab','roof')
    box(0,.36,2.52,12.1,8,.37,'pearl','stone')
    box(0,.36,2.89,10.8,7.45,1.15,'shadow','roof')
    box(0,.36,4.04,11,7.6,.24,'steel')
    box(0,4.64,2,5.2,1.69,.22,'steel',lit)
    for x in (-2.35,2.35):
        box(x,5.19,.2,.16,.16,1.81,'pearl')
    for i in range(4):
        box(0,5.22-.21*i,.2,4.1,.22,.07*(i+1),'pearl')
    for x in [-5,-4,-3,3,4,5]:
        box(x,4.3,.2,.15,.2,2.32,'pearl')
    # A continuous facade. The lower third flares into the podium, as seen from the river.
    def profile(y):
        return 3.54+1.74*max(0,1-(y-4.28)/32)**2
    def wall(lo,hi,z,x1,x2,x3,x4,mat):
        m.quad([(x1,lo,z),(x2,lo,z),(x4,hi,z),(x3,hi,z)],UV[mat],(0,0,z))
    def segment(lo,hi):
        a,b=profile(lo),profile(hi)
        for s in [-1,1]:
            z=s*2.78
            wall(lo,hi,s*2.71,-.8,.8,-.8,.8,'shadow')
            wall(lo,hi,s*2.74,-.21,.21,-.21,.21,'ice' if stage==6 else 'lab')
            for k in [-1,1]:
                wall(lo,hi,z,k*.8,k*a,k*.8,k*b,'awake' if stage==6 else 'glass')
                wall(lo,hi,s*2.82,k*.78,k*.89,k*.78,k*.89,lit)
                wall(lo,hi,s*2.83,k*.89,k*1.04,k*.89,k*1.04,'gold')
                beam((k*a,lo,z),(k*b,hi,z),.19,'gold')
                for t in [.32,.66]:
                    wall(lo,hi,s*2.795,k*(1+(a-1)*t),k*(1.065+(a-1)*t),
                         k*(1+(b-1)*t),k*(1.065+(b-1)*t),'copper')
            for k in [-1,1]:
                m.quad([(s*a,lo,.24*k),(s*a,lo,2.78*k),(s*b,hi,2.78*k),(s*b,hi,.24*k)],
                       UV['lab' if stage!=6 else 'awake'],(s,0,0))
            m.quad([(s*a,lo,-.24),(s*a,lo,.24),(s*b,hi,.24),(s*b,hi,-.24)],UV['steel'],(s,0,0))
            # Narrow mullions and continuous horizontal transoms like the Songdo tower.
            for i in range(4):
                y0=lo+i*(hi-lo)/4
                y1=y0+.073
                r0=profile(y0)
                r1=profile(y1)
                for k in (-1,1):
                    wall(y0,y1,s*2.805,k*1.04,k*r0,k*1.04,k*r1,'pearl')
                x0=s*(a+(b-a)*(y0-lo)/(hi-lo)+.024)
                x1=s*(a+(b-a)*(y1-lo)/(hi-lo)+.024)
                m.quad([(x0,y0,-2.78),(x0,y0,2.78),(x1,y1,2.78),(x1,y1,-2.78)],UV['steel'],(s,0,0))
            for j in (-1.45,1.45):
                m.quad([(s*(a+.02),lo,j-.045),(s*(a+.02),lo,j+.045),
                        (s*(b+.02),hi,j+.045),(s*(b+.02),hi,j-.045)],UV['pearl'],(s,0,0))
    y=4.28
    for i in range(min(stage-1,4)):
        for j in range(2):
            segment(y,y+4.05)
            y+=4.05
        w=profile(y)*2
        box(0,0,y,w+.13,5.67,.53,'shadow')
        box(0,0,y+.53,w+.15,5.7,.12,'steel')
        y+=.65
    if stage<5:
        # Exposed core, concrete floor plates and a travelling luffing crane.
        w=2*profile(y)
        box(0,0,y,w,5.65,.18,'stone','steel')
        box(0,0,y+.18,3.17,2.6,2.19,'stone','shadow')
        for s in [-1,1]:
            for k in [-1,1]:
                box(s*(w/2-.22),k*2.6,y+.18,.22,.24,1.93,'steel')
                box(s*(w/2-1.35),k*2.6,y+.18,.15,.18,2.27,'copper')
        box(0,0,y+1.27,w+.08,5.68,.19,'stone','steel')
        box(0,0,y+.29,w+.16,5.81,.76,'pool','stone')
        x=-2.16
        for j in range(6):
            for side in [-1,1]:
                box(x+side*.31,0,y+1.46+j,.12,.5,1,'hot')
                beam((x-.31,y+1.46+j,side*.24),(x+.31,y+2.46+j,side*.24),.065,'gold')
        box(x,0,y+7.46,1.05,1,.4,'hot')
        box(x+.67,.13,y+7.66,.78,.8,.69,'lab','hot')
        box(x+2.54,0,y+8.35,13.7,.59,.35,'hot')
        for j in range(16):
            a=x-4.18+.84*j
            beam((a,y+8.49,0),(a+.42,y+9.02,0),.072,'gold')
            beam((a+.42,y+9.02,0),(a+.84,y+8.49,0),.072,'gold')
        box(x+2.54,0,y+9.02,13.7,.17,.13,'hot')
        box(x-3.72,0,y+7.45,1.22,1,.94,'stone')
        for j in (-1,1):
            beam((x+.8*j,y+8.54,0),(x,y+10.95,0),.13,'hot')
            beam((x+(-4 if j<0 else 8),y+9.09,0),(x,y+10.95,0),.053,'shadow')
        box(x+7.3,0,y+5.49,.06,.06,2.87,'shadow')
        box(x+7.3,0,y+5.24,.27,.3,.29,'hot')
    else:
        box(0,0,y,7,5.52,1.26,'louver','stone')
        box(0,0,y+1.26,7.12,5.67,.18,'gold')
        box(0,0,y+1.44,4.13,3.65,1.12,'steel','roof')
        for s in [-1,1]:
            box(s*3.15,2.56,y+1.44,.21,.21,.26,'red')
            box(s*2.65,0,y+1.44,.75,3.51,.39,'roof','louver')
        mast=y+2.56
        if stage==6:
            # Two glazed control floors, a rooftop instrument platform and aerials.
            box(0,0,mast,5.3,4.3,2.58,'awake','steel')
            box(0,0,mast+2.58,5.5,4.45,.21,'ice')
            for side in [-1,1]:
                for end in [-1,1]:
                    box(side*2.65,end*2.13,mast,.22,.22,3.16,'pearl')
                box(side*1.76,0,mast+2.79,.16,.16,2.32,'gold')
                box(side*1.76,0,mast+5.11,.18,.18,.27,'red')
            mast+=2.79
        box(0,0,mast,1.14,1.23,1.1,'louver','steel')
        box(0,0,mast+1.1,.43,.43,1.42,'shadow')
        box(0,0,mast+2.52,.18,.18,2.31 if stage==5 else 4.74,'steel')
        box(0,0,mast+(4.83 if stage==5 else 7.26),.24,.24,.3,'red')
    return m

def export(stage,mesh):
    # Use the same binary writer as the port, embedding landmark material names too.
    mesh.P=[v+np.array([OFFSET,0,0]) for v in mesh.P]
    name=f'{PREFIX}_{stage}'
    path=DEST/(name+'.mesh')
    count=write_mesh(path,name+'Shape',mesh,ATLAS+'_diffuse.dds')
    data=path.read_bytes()
    def string(s):
        return struct.pack('<I',len(s)+1)+s.encode()+b'\0'
    for old,new in [('PdxMeshTrain','PdxMeshAdvancedSnow'),('nonormal.dds',ATLAS+'_normal.dds'),
                    ('noproperties.dds',ATLAS+'_specular.dds')]:
        assert data.count(string(old))==1
        data=data.replace(string(old),string(new))
    path.write_bytes(data)
    print(name,count,'triangles')

if __name__=='__main__':
    DEST.mkdir(parents=True,exist_ok=True)
    for stage in range(1,7):
        export(stage,model(stage))
