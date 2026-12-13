from architecture import *
entrance='01  盛安街 · 校门及题字'
garden='08  子云亭与墨池'
mahogany=shader('漆木 · 硃砂','943E32',.38,0,4,'793A2C')
cedar=shader('木栏 · 桐油','C38452',.52,0,7,'A56840')
sign=shader('校名石 · 花岗岩','A49786',.6,0,'plinth','BCB0A0','918272')
script=shader('紫铜校名','602128',.36,.47)
ink=shader('匾额 · 乌木','301F1C',.42)
gold=shader('贴金','F5DFA0',.36,.35)
cobalt=shader('门牌蓝','14509A')
pond=shader('墨池 · 水面','485443',.117,.38,2.5,'66704D')
lily=[shader('浮叶',h) for h in ['7E9C42','576D33','A9BD62']]
fonts={}
def lettering(s,x,y,z,w,h,m,g,tilt=0,font='STXINGKA.TTF',depth=.02):
    if font not in fonts:fonts[font]=bpy.data.fonts.load('C:/Windows/Fonts/'+font)
    t=bpy.data.curves.new(s,'FONT');t.body=s;t.font=fonts[font];t.align_x='CENTER';t.align_y='CENTER'
    t.extrude=depth;t.bevel_depth=.006;t.bevel_resolution=2;t.resolution_u=10;t.materials.append(m)
    ob=bpy.data.objects.new(s,t);col(g).objects.link(ob)
    from core import T
    c,a,ox,oy,oz=T
    ob.location=(ox+c*x-a*y,oy+a*x+c*y,oz+z)
    ob.rotation_euler=(pi/2-tilt,0,atan2(a,c))
    bpy.context.view_layer.update()
    bb=[Vector(v) for v in ob.bound_box];mi,ma=bb[0],bb[6]
    mesh=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    mesh.transform(Matrix.Diagonal((w/(ma.x-mi.x),h/(ma.y-mi.y),1.,1.))@Matrix.Translation(-(ma+mi)*.5))
    bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(t)
    new=bpy.data.objects.new(s,mesh);col(g).objects.link(new)
    new.location=(ox+c*x-a*y,oy+a*x+c*y,oz+z);new.rotation_euler=(pi/2-tilt,0,atan2(a,c))
def gate():
    with part('临街花篮与六角壁灯',entrance):
        saved=random.getstate()
        for x in row(14,55.47,-36.05):
            for y in [.58,1.41]:
                rod(wood,(x,y,1.92),(x,y,2.24),.126,.315,12)
                for a in range(8):
                    v=tau*a/8
                    rod(iron,(x+.13*cos(v),y+.13*sin(v),1.91),(x+.32*cos(v),y+.32*sin(v),2.26),.012)
                for _ in range(39):
                    u=x+rf(-.263,.263);v=y+rf(-.2,.2);z=rf(2.21,2.41)
                    rod(pine,(u,v,z-.09),(u+.03,v,z),.048,.069,5)
                    if random.random()<.36:rod(red,(u,v,z),(u,v,z+.064),.023,.054,6)
        for x in [-13,-25,-37,-49]:
            rod(iron,(x,4.97,0),(x,4.97,3.36),.056)
            rod(iron,(x,4.97,0),(x,4.97,.46),.16,.095)
            rod(lit,(x,4.97,3.36),(x,4.97,3.84),.14,.225,6)
            rod(iron,(x,4.97,3.84),(x,4.97,4.02),.289,.022,6)
        random.setstate(saved)
    with part('校名石墙 · 斜切面与弧端花台',entrance,.027):
        p=[(1.23,.14,.04),(12.3,.14,.04),(12.3,1.06,.04),(1.23,1.06,.04),(1.92,.62,2.78),(12.3,.62,2.78),(12.3,1.06,2.78),(1.92,1.06,2.78)]
        import core
        core.cur.geo(sign,p,BOX)
        for r,h,m in [(1.02,.56,sign),(1.05,.63,stone),(.91,.653,earth)]:
            pts=[(1.31,.25),(1.31,.25-r),(11.2,.25-r)]+[(11.2+r*cos(a*pi/26),.25+r*sin(a*pi/26)) for a in range(-12,1)]
            prism(m,pts,h-.079 if h>.6 else .01,h)
        for i,(s,clr) in enumerate([(0,'388C86'),(.4,'496454'),(.8,'2F485B')]):
            mm=shader('校徽 · 水纹',clr,.32,.35)
            for j in (0,1):
                arc=[(2.21+s+j*.35+.21*cos(t*pi/12),.348+i*.014,1.45+.095*i+.12*sin(t*pi/12)) for t in range(13)]
                for a,b in zip(arc,arc[1:]):rod(mm,a,b,.024)
        for x in [-8.1,12.61]:
            box(B,x,1,1.88,.72,.78,3.76)
            box(granite,x,1,3.78,.95,.98,.18)
        box(cobalt,12.61,.585,3.34,.61,.05,.43)
        for x in [3.08,5.21,7.35,9.53,11.12]:
            for j in range(144):
                t=rf(0,tau);a=x+rf(-1.1,1.1);b=rf(-.12,.21);h=rf(.94,1.37)
                face(pick(lily[:2]),[(a-.021,b,.63),(a+.021,b,.63),(a+.12*cos(t),b+.11*sin(t),h)])
    lettering('成都墨池书院小学',7.45,.414,1.805,7.32,.914,script,entrance,.174,depth=.051)
    lettering('盛安街',12.61,.55,3.428,.423,.11,ivory,entrance,font='simhei.ttf',depth=.003)
    lettering('699号',12.61,.55,3.244,.45,.126,ivory,entrance,font='simhei.ttf',depth=.003)
    with part('门房 · 砖墙与金属瓦',entrance,.013):
        box(peach,4.86,4.34,1.88,5.43,4.37,3.76)
        for x,y,r,l in sides(4.86,4.34,5.43,4.37):
            with at(x,y,r):
                box(granite,0,0,.32,l+.08,.14,.62)
                win(0,-.04,1.11,l*.57,1.64,3)
                box(cool,0,-.2,3.58,l+.84,.44,.42)
        hip(4.86,4.34,5.45,4.4,3.95,1.44,.77,cool)
        frame(cool,4.86,4.34,6.59,5.57,3.66,.64,.58)
    with part('不锈钢伸缩门',entrance):
        for i in range(24):
            a=-7.64+i*.283
            for b in [.81,1.17]:
                rod(alu,(a,b,.13),(a,b,1.79),.033)
                for z in [.21,.95]:
                    for t in [0,1]:rod(alu,(a+.28*t,b-.043,z),(a+.28*(1-t),b-.043,z+.71),.021)
            rod(alu,(a,.81,1.79),(a,1.17,1.79),.033)
            rod(iron,(a,.75,.103),(a,.94,.103),.104)
        box(alu,-.81,.99,.92,.39,.54,1.81)
        box(dark,-.81,.699,1.08,.325,.032,1.16)
        for x in [-7.64,-.47,1.19]:rod(alu,(x,1,0),(x,1,1.39),.084)
        for x in [1.33,1.73]:box(B,x,2,1.02,.26,2.7,2.04)
def pavilion():
    with part('荷塘 · 岸石与水生植物',garden):
        a,b=-25,55.64
        pts=[(a+10.7*cos(t),b+6.25*sin(t)) for t in [j*tau/128 for j in range(128)]]
        prism(pond,pts,.012,.114)
        for i in range(450):
            t=rf(0,tau);r=rf(.968,1.028);x=a+10.7*r*cos(t);y=b+6.25*r*sin(t)
            rod(pick([stone,concrete,granite]),(x,y,.07),(x+.021,y,.16+rf(0,.14)),rf(.115,.31),rf(.08,.18),6)
        for i in range(43):
            t=rf(0,tau)
            for j in range(25):
                r=rf(.52,.91);v=t+rf(-.119,.119)
                x=a+10.7*r*cos(v);y=b+6.25*r*sin(v)
                disk(pick(lily),x,y,rf(.119,.136),rf(.043,.121),10)
                if random.random()<.028:rod(ivory,(x,y,.125),(x,y,.21),.013,.055,6)
        for x,y in [(-16,53),(-20,50),(-31,60),(-35,54)]:
            for i in range(8):
                t=x+rf(-.61,.61);u=y+rf(-.6,.6)
                rock=pick([edge,granite,concrete]);h=rf(.26,.92);rad=rf(.25,.58)
                rings=[]
                for v,w in [(-.08,.83),(.28,1),(.75,.8),(1,.44)]:
                    rings.append([(t+rad*(w*rf(.83,1.18)*cos(a)+v*.18),u+rad*w*sin(a)*.81,h*(v+rf(-.12,.1))) for a in [k*tau/9 for k in range(9)]])
                for low,high in zip(rings,rings[1:]):
                    for j in range(9):
                        face(rock,[low[j-1],low[j],high[j]])
                        face(rock,[low[j-1],high[j],high[j-1]])
                face(rock,rings[-1])
        for x,y in [(-16,53),(-20,49.8),(-31,60),(-35,54),(-33,59),(-29,60.4),(-14.7,55.94)]:
            for i in range(290):
                u=rf(0,tau);r=rf(.09,.87)
                a,b=x+r*cos(u),y+r*sin(u)
                h=rf(.21,.87);r2=rf(.12,.45)
                face(pick(lily),[(a-.022,b,.09),(a+.022,b-.017,.09),(a+r2*cos(u),b+r2*sin(u),h)])
    with part('小石拱桥 · 雕栏',garden,.015):
        with at(-33.26,55.7):
            for i in range(28):
                y=-5.04+i*.36;z=.19+.81*(1-(y/5.04)**2);z2=.19+.81*(1-((y+.36)/5.04)**2)
                beam(granite,(0,y,z),(0,y+.36,z2),2.1,.24)
                for s in [-.93,.93]:
                    beam(stone,(s,y,z+.74),(s,y+.36,z2+.74),.15,.12)
                    beam(granite,(s,y,z+.31),(s,y+.36,z2+.31),.14,.34)
                    if i%4==0:box(granite,s,y,z+.47,.224,.22,.88)
    # Six-sided wooden deck, pendant fretwork, bracket arms and swept tile roof
    with at(-23,54.55,pi/2):
        with part('子云亭 · 木栈台与靠背',garden,.012):
            rod(wood,(0,0,.1),(0,0,.39),3.87,n=6)
            for i in range(-18,19):
                y=i*.18;box(cedar,0,y,.415,7.73-abs(y)*1.155,.173,.06)
            rod(granite,(0,0,.44),(0,0,.62),2.48,n=6)
            rod(stone,(0,0,.62),(0,0,.69),2.51,n=6)
            for i in range(6):
                with at(0,0,i*pi/3):
                    if i!=3:
                        for a in row(4,3.84):box(cedar,a,-3.29,.805,.088,.093,.762)
                        for z in [.76,1.087]:box(cedar,0,-3.29,z,3.86,.084,.067)
                    if i not in [0,3]:
                        for a in row(12,2.17):beam(cedar,(a,-1.87,1.04),(a,-2.17,1.73),.05)
                        box(cedar,0,-2.17,1.73,2.29,.128,.098)
                        box(wood,0,-1.86,1.04,2.22,.485,.12)
                    rod(mahogany,(1.115,-1.932,.69),(1.115,-1.932,4.2),.143,n=16)
                    rod(granite,(1.115,-1.932,.6),(1.115,-1.932,.92),.195,n=12)
                    box(mahogany,0,-1.93,4.06,2.39,.343,.43)
                    for z in [3.35,3.42,3.69,3.77]:box(cedar,0,-1.93,z,2.22,.086,.053)
                    for j,a in enumerate(row(9,1.93)):
                        box(cedar,a,-1.93,3.553,.041,.068,.29)
                        box(cedar,a+.094,-1.93,3.615 if j%2 else 3.5,.183,.06,.046)
                    for s in [-1,1]:
                        beam(wood,(s*1,-1.93,2.88),(s*.55,-1.93,3.37),.109,.118)
                        for j in range(3):box(wood,s*1.1,-1.96-j*.096,4.31+j*.144,.56+j*.198,.59+.21*j,.139)
                        box(ink,s*.993,-2.077,2.51,.2,.093,1.92)
                        if i==0:
                            for j,ch in enumerate('清风徐来水波不兴' if s<0 else '翰墨飘香书声满院'):
                                lettering(ch,s*.993,-2.147,3.27-j*.216,.122,.143,gold,garden,font='simkai.ttf',depth=.005)
                    box(ink,0,-2.18,4.011,1.6,.115,.58)
                    lettering('子云亭',0,-2.265,4.01,1.25,.365,gold,garden,depth=.013)
            for j in range(16):box(cedar,0,3.36+j*.171,.365-j*.012,1.62,.165,.139)
            for s in [-1,1]:
                for j in range(4):box(cedar,s*.764,3.35+j*.843,.661-j*.057,.1,.1,.81)
                for z in [.83,1.06]:beam(cedar,(s*.764,3.35,z),(s*.764,5.88,z-.171),.076)
        with part('子云亭 · 起翘筒瓦与宝顶',garden):
            def pt(u,t):
                r=3.25*(1-t)
                return (u*r/2,-r*.866,4.61+.36*abs(u)**3*(1-t)**4+.69*t+.79*t*t)
            for i in range(6):
                with at(0,0,i*pi/3):
                    for j in range(24):
                        u,v=j/12-1,(j+1)/12-1
                        for k in range(9):
                            a,b=k/9,(k+1)/9
                            p,q=pt(u,a),pt(u,b)
                            face(roof,[p,pt(v,a),pt(v,b),q] if k<8 else [p,pt(v,a),q])
                            rod(seam,p,q,.049*(1-a),max(.006,.049*(1-b)))
                            if not j:rod(cool,p,q,.117)
                        beam(wood,Vector(pt(u,0))-Vector((0,0,.107)),Vector(pt(v,0))-Vector((0,0,.107)),.123,.133)
                        beam(cedar,Vector(pt(u,0))-Vector((0,0,.19)),(u*1.04,-1.84,4.59),.087,.096)
                    rod(seam,pt(-1,0),(-1.73,-2.99,5.33),.16,.027)
            for z,r,r2 in [(6,.32,.21),(6.18,.22,.31),(6.36,.3,.154),(6.54,.18,.21),(6.72,.218,.025)]:
                rod(cool,(0,0,z),(0,0,z+.183),r,r2,16)

