from core import *
grove='11  园林 · 乔木与绿篱'
bg='12  街区背景 · 示意'
bark=shader('香樟 · 树皮','443932',.84,0,8,'8C806B')
def colours(cs):return [shader('叶 · '+s,s,.79,0,'leaf') for s in cs.split()]
sets=[colours(c) for c in ['223B23 364A24 536F35 647B39 879E4B','344F30 436236 537533 739445 A1B95B','193A29 29492C 3F5A33 556F32 7B904D','66201D 88372B AB412F BC4C2D E0883F','485B22 5B6D20 738833 939936 A3B340','23371F 30491F 425527 526A2C 637D37']]
def ball():
    theta=rf(0,tau);t=rf(-1,1);v=sqrt(1-t*t);k=random.random()**.333
    return Vector((k*cos(theta)*v,k*sin(theta)*v,k*t))
def foliage(mesh,o,scale,count,colors,size):
    for i in range(count):
        d=ball();p=o+Vector((d.x*scale[0],d.y*scale[1],d.z*scale[2]))
        j=max(0,min(4,int(rf(.1,3.9)+d.z*1.6)))
        k=rf(.68,1.32)*size;theta=rf(0,6.283);tilt=rf(-1.22,.75)
        a=Vector((k*cos(theta)*cos(tilt),k*sin(theta)*cos(tilt),k*sin(tilt)))
        b=Vector((-k*.49*sin(theta),k*.49*cos(theta),k*rf(-.31,.3)))
        mesh.geo(colors[j],[tuple(p-a),tuple(p+b),tuple(p+a),tuple(p-b),tuple(p+Vector((0,0,.2*k)))],[(0,3,4,1),(1,4,3,2)])
def tree(idx):
    with part('香樟' if idx!=3 else '红枫',grove,center=False) as t:
        co=sets[idx]
        root=Vector((.13,-.03,2.8))
        rod(bark,(0,0,-.14),root,.226,.152,12)
        for i in range(14):
            u=2.4*i+rf(-.27,.27);z=3.89+.285*i;r=rf(1.38,2.58)*(1-(i/16)**3)
            a=Vector((0,0,1.84+i*.17))
            b=Vector((cos(u)*r*.49,sin(u)*r*.49,z*.76))
            c=Vector((cos(u)*r,sin(u)*r,z))
            rod(bark,a,b,.105,.069);rod(bark,b,c,.068,.026)
            for j in range(6):
                p=c+ball()*1.43
                rod(bark,b.lerp(c,.65),p,.032,.014,5)
                for k in range(4):
                    q=p+ball()*.89
                    rod(bark,p,q,.017,.004,4)
                    foliage(t,q,(.66,.61,.52),63,co,.125)
        for i in range(6):rod(bark,(0,0,.67),(.43*cos(i),.43*sin(i),-.02),.11,.145)
    return t.obj
def bush(i):
    with part('修剪灌木',grove,center=False) as t:
        foliage(t,Vector((0,0,.51)),(.596,.59,.55),1480,sets[i],.065)
    return t.obj
def planting():
    trees=[tree(i) for i in range(5)];shrubs=[bush(i) for i in range(6)]
    def plant(x,y,s=1,i=None,g=grove):
        t=trees[i if i!=None else pick([0,1,2])]
        inst(t,g,x,y,0,(s,s,s*rf(.93,1.18)),rf(0,tau))
    def hedge(x,y,z,w,d,h,i=5,n=1):
        for a in row(n,w,x):inst(shrubs[i],grove,a,y,z,(1.31*w/n,d,h*rf(.89,1.1)),pick([0,pi]))
    for x in row(23,137,7):
        plant(x,114.6,rf(.74,1.13))
        if x<-13 or x>14:plant(x,-2.56,rf(.75,1.22))
        if x>16:hedge(x,1.84,.02,6,1.19,.93,5,5)
    for y in row(19,111,59):
        for x in [-62.48,81.16]:plant(x,y,rf(.79,1.17))
        if y<88:plant(74.36,y,rf(.68,1.04))
        hedge(-62.57,y,.05,2.51,6.64,1.44,0,2)
    for y in [9,15,21,27,33,39,48,55,62,69,76,83]:
        plant(8.5,y,rf(.48,.77))
        hedge(8.83,y,0,1.81,6.62,1.13,2,2)
    for x,y,s,i in [(11,3.69,.91,1),(-7,21,.65,2),(-6,28,.97,0),(-12,60.5,.68,1),(-11,47,.76,2),(-38,57,.96,1),(-40,50,.75,2),(-29,44,.81,0),(-34,46,.66,3),(-16,45,.76,1),(-32,61,.54,2),(-21,60.8,.63,0),(-16,61,.39,3),(-36,81,.91,0),(-28,84,.81,1),(-19,92,.85,0),(-31,93,.63,3),(-9,93,1,2),(11,89,.87,2),(74,87,.76,0),(6,40,.42,3)]:
        plant(x,y,s,i)
    for x in row(8,10,6.73):
        hedge(x,-.31,.63,1.4,.74,.46,0,3)
        hedge(x,.099,.64,1.41,.56,.68,5,3)
    for x,y in [(-11,2),(-7.51,9),(1.38,5),(2.01,16),(-9,25),(-12,25)]:
        with part('造型罗汉松',grove):
            rod(bark,(x,y,0),(x+.12,y,2.73),.08,.04)
            box(stone,x,y,.32,.86,.85,.64)
        for j in range(4):
            r=1.69-.196*j;hedge(x+rf(-.26,.26),y,.61+.56*j,r,r,.8,2)
    for x,y,w in [(-18,45,12),(-33,44,12),(-25,61.3,19),(-24,92,18),(-35,82,11),(-37,112,38),(35,112,48)]:
        for j in range(2):hedge(x,y+j*.75,.04,w,1.45,rf(.68,1.4),pick([0,1,2]),int(w/.9))
    for j in range(49):
        a=rf(0,tau);x=-25+11.55*cos(a);y=55.6+6.29*sin(a)
        if x<-29 or x>-18 or y>59:hedge(x,y,.09,1.12,1.16,rf(.52,1.18),pick([4,1,2]))

    # Street trees and simplified neighbours are isolated for easy hiding.
    for x in row(30,220):
        plant(x,-24,rf(.91,1.49),g=bg)
        plant(x,125,rf(.87,1.39),g=bg)
    for y in row(24,157,52):
        plant(-70,y,1.23,g=bg);plant(114,y,1.14,g=bg)
    with part('远景 · 简化体量',bg):
        box(paving,6,-23,-.12,210,6,.24)
        for x,y,w,d,h in [(-105,33,42,20,16),(-105,72,42,13,12),(0,-62,55,19,15),(-44,-54,25,13,17),(63,-58,29,13,13),(-54,162,43,17,58),(7,178,50,16,66),(69,164,41,19,62)]:
            box(concrete,x,y,h/2,w,d,h)
            for z in range(2,h-1,3):
                frame(pick(glass),x,y,w,d,z,1.65,.11)
            for a in row(round(w/4),w,x):box(stone,a,y,h/2,.84,d+.66,h+.1)
            box(stone,x,y,h,w+1,d+1,.64)


    for x in row(34,225):
        for y in [132,141]:
            plant(x+rf(-2,2),y,rf(1.07,1.87),g=bg)
    for y in row(23,143,52):
        plant(-78,y,rf(1.22,1.77),g=bg)
    with part('街坊 · 步道与行车道',bg):
        box(paving,5,122,-.13,158,8,.248)
        box(asphalt,3,129,-.14,174,6,.116)
        box(paving,-68,61,-.2,7,129,.28)
        for x in [93,103]:
            for y in row(20,164,68):box(ivory,x,y,-.111,.133,3.84,.015)
        box(grass,98,62,-.103,2.64,134,.17)
        for x in row(14,117,7):box(ivory,x,129,-.071,3.11,.108,.011)
    for y in [81.63,90.89]:
        for x in [-.06,-9.72]:
            inst(trees[1],grove,x,y,.18,(.375,.375,.978),rf(0,tau))
    for t in trees+shrubs:bpy.data.objects.remove(t,do_unlink=True)
