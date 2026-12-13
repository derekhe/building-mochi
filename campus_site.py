from landmarks import *
grounds='10  街道与场地'
sports='09  运动场与看台'
track=shader('跑道 · EPDM','AC493B',.85,0,68,'CF6B52')
court=shader('球场 · 硅PU','508E80',.85,0,35,'86A990')
turf=[shader('草坪 · 双拼',a,.88,0,26,b) for a,b in [('578634','99BA53'),('346534','669745')]]
creamline=shader('场地 · 划线','F7F3DD')
net=shader('围网','195549',.55,.17)
terrace=shader('红砖广场','A4604A',.78,0,'tile','BD806C','73574D')
def sportsfield():
    with part('塑胶跑道 · 四道与起跑线',sports):
        box(track,32.4,44.5,.021,44,84,.046)
        box(court,63.1,48,.024,17.29,78,.046)
        for i in range(5):
            r=16.04+i*1.15
            for s in [-1,1]:
                circle(creamline,32.4,44.5+23*s,.058,r,.061,0 if s>0 else pi,pi,84)
                box(creamline,32.4+s*r,44.5,.058,.061,46,.012)
            for j in range(8):box(creamline,50.74,66-j*5,.059,4.63,.066,.012)
            for j in range(5):box(creamline,14.08,19+j,.059,4.63,.067,.012)
        for v in [12.8,76.18]:
            box(court,32.4,v,.058,16.93,7.44,.027)
            for u in row(8,17,32.4):box(creamline,u,v,.08,.046,7.36,.015)
    with part('足球场 · 人造草坪与球门',sports):
        with at(32.4,44.5):
            for j,a in enumerate(row(12,46)):box(turf[j%2],0,a,.061,30.53,46/12,.039)
            frame(creamline,0,0,28,43,.092,.015,.111)
            box(creamline,0,0,.093,28,.103,.014)
            circle(creamline,0,0,.094,4,.1)
            disk(creamline,0,0,.102,.159)
            for a in [0,pi]:
                with at(0,-21.5*cos(a),a):
                    for w,d in [(14,6),(6.58,2.4)]:
                        line(creamline,[(-w/2,0),(-w/2,d),(w/2,d),(w/2,0)],.095,.1)
                    circle(creamline,0,4.32,.095,3,.1,.604,pi-1.208,36)
                    disk(creamline,0,4.33,.103,.155)
                    for x in [-1.61,1.61]:
                        rod(ivory,(x,0,.1),(x,0,2.16),.056)
                        rod(ivory,(x,-1.32,.1),(x,0,2.16),.036)
                        rod(ivory,(x,-1.32,.1),(x,0,.1),.036)
                    rod(ivory,(-1.61,0,2.16),(1.61,0,2.16),.054)
                    for x in row(23,3.22):beam(ivory,(x,-1.32,.1),(x,0,2.16),.008)
                    for j in range(14):box(ivory,0,-1.32*j/14,2.16-2.06*j/14,3.22,.009,.009)
    with part('篮球架 · 场线与训练器械',sports):
        for v in [24,70.8]:
            with at(63.13,v):
                frame(ivory,0,0,14.5,27.5,.061,.012,.068)
                box(ivory,0,0,.065,14.5,.077,.013)
                disk(track,0,0,.059,1.81);circle(ivory,0,0,.076,1.8,.075)
                for a in [0,pi]:
                    with at(0,-13.75*cos(a),a):
                        box(track,0,2.89,.056,4.95,5.78,.019)
                        frame(ivory,0,2.89,4.95,5.78,.074,.014,.081)
                        circle(ivory,0,5.78,.072,1.8,.07)
                        circle(ivory,0,1.52,.071,6.48,.075,0,pi,54)
                        box(green,0,-.78,.45,1.04,1.42,.8)
                        beam(green,(0,-.86,.32),(0,-.47,3.44),.23)
                        beam(green,(0,-.47,3.39),(0,1.24,3.49),.158)
                        box(lit,0,1.24,3.51,1.84,.067,1.07)
                        box(ivory,0,1.24,2.98,1.89,.159,.111)
                        circle(red,0,1.57,3.06,.245,.036)
                        for j in range(10):
                            t=tau*j/10;rod(ivory,(.245*cos(t),1.57+.245*sin(t),3.06),(.15*cos(t),1.57+.15*sin(t),2.65),.008)
        for v in row(6,17,43):
            for x in [59,61.6]:rod(cobalt,(x,v,.04),(x,v,2.32),.059)
            rod(alu,(59,v,2.27),(61.6,v,2.27),.044)
    with part('操场 · 西看台与背景屏',sports,.023):
        with at(66.8,46,-pi/2):
            for i in range(5):box(granite,0,.32*i,.085+i*.145,21-i*.48,4.25-.4*i,.17)
            for x in [-6.95,0,6.95]:
                box(cream,x,2.01,3.25,6.71,.44,5.39)
                box(dark,x,1.74,3.3,6.23,.19,4.52)
                box(blue,x,1.618,3.3,6.1,.05,4.36)
    with part('球网 · 照明灯杆',sports):
        for x in [11.15,53.68]:
            for y in row(19,78,44.5):rod(net,(x,y,0),(x,y,5.4),.059)
            for z in row(30,5.38,2.7):box(net,x,44.5,z,.013,78,.013)
            for y in row(351,78,44.5):box(net,x,y,2.7,.014,.014,5.39)
            for y in [15,44.5,74]:
                rod(alu,(x,y,0),(x,y,12.4),.137,.069)
                for z in [12.45,12.92]:
                    for v in [-.58,0,.58]:
                        box(cool,x,y+v,z,.32,.51,.39)
                        box(ivory,x+(.17 if x<30 else -.17),y+v,z,.046,.438,.293)
        rod(alu,(8.21,43,.2),(8.21,43,13.84),.104,.048,16)
        box(granite,8.21,43,.18,2,3,.39)
        for j in range(20):
            def p(k,z):return (8.21+.18*sin(k*.54),43+k*.132,z-.27*k/20+.076*sin(k*.46))
            face(red,[p(j,12.04),p(j+1,12.04),p(j+1,13.78),p(j,13.78)])
        for y,z,r in [(43.48,13.35,.248),(43.9,13.64,.085),(44.09,13.49,.085),(44.11,13.25,.085),(43.92,13.05,.085)]:
            pts=[(y+r*cos(pi/2+j*pi/5)*(1 if j%2==0 else .4),z+r*sin(pi/2+j*pi/5)*(1 if j%2==0 else .4)) for j in range(10)]
            for s in [-1,1]:face(yellow,[(8.21+s*.027+.18*sin((v-43)*.54/.132),v,h) for v,h in pts])
def site():
    with part('盛安街 · 场地与路面',grounds):
        box(grass,6,55,-.54,680,640,.62)
        box(paving,7,59,-.16,142.6,118,.32)
        box(paving,6,-3,-.165,169,6.3,.33)
        box(asphalt,0,-13,-.196,360,14,.15)
        box(asphalt,98,70,-.196,24,165,.15)
        for y in [-6,-20]:box(granite,6,y,-.059,167,.26,.135)
        for y in [-12.87,-13.13]:box(yellow,0,y,-.108,166,.085,.01)
        for x in row(25,180):
            for y in [-9.6,-16.4]:box(ivory,x,y,-.104,3,.12,.011)
        for x in [76,-44]:
            for y in row(14,13,-13):box(ivory,x,y,-.107,4,.47,.014)
        for x in row(5,20,1):
            for y in [4,8,12,16,20,24,28]:box(terrace,x,y,.006,3.61,3.61,.012)
        for x in row(9,36,-24):
            for y in [79,83,87,91,95]:box(terrace,x,y,.009,3.63,3.63,.015)
        for x,y,w,d in [(-39,53,6,18),(-12,53,4,17),(-25,59,22,6),(-26,45,23,4),(-21,91,22,4),(-35,83,13,4),(-62,60,3,113),(6,114,133,5),(75,45,6,85),(9,47,2,81),(-36,1.55,42,.67),(42,1.3,61,2.2)]:
            box(grass,x,y,.037,w,d,.081);frame(stone,x,y,w,d,.067,.15,.177)
        box(grass,81,60,-.07,9,119,.23)
        box(asphalt,-36.64,3.61,.017,48.9,3.18,.038)
        for y in [1.966,5.24]:box(granite,-36.64,y,.061,49,.14,.14)
        for y in [52.75,86.25]:
            box(terrace,-4.46,y,.022,15.8,4.56,.031)
        for y in [81.63,90.89]:
            for x in [-.06,-9.72]:
                box(grass,x,y,.12,2.34,2.34,.24)
                frame(granite,x,y,2.36,2.36,.178,.34,.19)
                for j in range(3):
                    u=tau*j/3
                    rod(wood,(x+1.2*cos(u),y+1.2*sin(u),.19),(x+.09*cos(u),y+.09*sin(u),2.86),.061)
        with at(-12.61,90):
            disk(granite,0,0,.042,3.4)
            circle(edge,0,0,.066,3.23,.143)
            circle(edge,0,0,.066,2.85,.068)
    with part('红砖围墙与铁艺',grounds):
        for x,y,r,l in [(-36.05,1,0,55.47),(45.31,1,0,65.48),(-64,59,-pi/2,118),(78,59,pi/2,118),(7,118,pi,142)]:
            with at(x,y,r):
                n=round(l/4)
                box(B,0,0,.25,l,.4,.5);box(granite,0,0,.53,l,.48,.095)
                for z in [.75,2.35,2.58]:box(railing,0,0,z,l,.068,.074)
                for a in row(round(l/.165),l):box(railing,a,0,1.63,.032,.035,2.07)
                for a in row(n,l):
                    box(B,a,0,1.42,.56,.52,2.84)
                    box(granite,a,0,2.87,.68,.64,.13)
    with part('步道与庭院路灯',grounds):
        for x in row(8,166):
            if abs(x)<15:continue
            rod(alu,(x,-5,.01),(x,-5,8.54),.13,.065)
            beam(alu,(x,-5,8.35),(x,-7,9.1),.086)
            box(cool,x,-7,9.08,.36,1.32,.12)
        for x in [-8.18,6.38]:
            for y in [7,23,38,57,75,94]:
                rod(iron,(x,y,.01),(x,y,3.27),.068,.041)
                rod(iron,(x,y,.01),(x,y,.46),.18,.111)
                rod(lit,(x,y,3.27),(x,y,3.75),.115,.243,6)
                rod(iron,(x,y,3.75),(x,y,3.95),.32,.043,6)

