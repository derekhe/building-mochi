from core import *
# All dimensions in metres. Local X points west and Y points south.
peach=shader('外墙 · 陶土色劈开砖','D48B62',.77,0,'brick','C17D57','C78770')
cream=shader('外墙 · 暖白真石漆','EFE4CA',.75,0,6,'FFEDC8')
shadow=shader('外墙 · 米灰腰线','C7B799')
granite=shader('基座 · 荔枝面灰麻','BCB6A9',.61,0,'plinth','D7D3C9','736F67')
roof=shader('屋面 · 石墨小瓦','393E45',.6,0,'slate','55575B','242933')
seam=shader('屋面 · 斜脊','5D6063',.43,.15)
cool=shader('檐下 · 铝格栅','45454A',.64,.22)
railing=shader('栏杆 · 灰蓝','363D47',.38,.52)
wood=shader('木作 · 栗棕','75412E',.55,0,4,'914D2B')
bronze=shader('楣板 · 拉丝金','BB8B54',.36,.52)
black=shader('开口 · 暗部','151A1C')
pine=shader('垂绿','415E2D',.74)
H=4.1
E=4*H+.32
admin='02  行政楼与入口架空层'
east='06  东侧综合楼与空中连廊'
gym='07  体育馆与餐厅'
def hip(x,y,w,d,z,h,over=.92,trim=cream,flat=0):
    if w<d:
        with at(x,y,pi/2):hip(0,0,d,w,z,h,over,trim,flat)
        return
    with at(x,y):
        for a,b,c,mat in [(-.34,.15,.10,shadow),(-.19,.19,.25,trim),(-.065,.07,over,shadow),(.02,.14,over+.05,trim),(.12,.085,over+.08,cool)]:
            box(mat,0,0,z+a,w+2*c,d+2*c,b)
        A=w*.5+over+.08;D=d*.5+over+.08;k=D*(1-flat)
        for u,v,rot,L in sides(0,0,A*2,D*2):
            with at(u,v,rot):
                l=L/2
                face(roof,[(-l,0,z+.15),(l,0,z+.15)]+([(l-k,k,z+h),(-l+k,k,z+h)] if l-k>.001 else [(0,k,z+h)]))
                beam(seam,(-l,0,z+.18),(-l+k,k,z+h+.052),.17,.15)
                if l>k:box(seam,0,k,z+h+.05,2*(l-k),.18,.12)
                for a in row(round(L/.255),L):
                    b=min(l-abs(a),k)
                    beam(seam,(a,0,z+.16),(a,b,z+.16+(h-.15)*b/k),.034,.033)
        if flat:box(felt,0,0,z+h-.06,2*(A-k),2*(D-k),.12)
def win(x,y,b,w,h,n=3,deep=False):
    with at(x,y,z=b):
        box(black,0,0,h/2,w,.05,h)
        for u in row(n,w):box(pick(glass),u,-.035,h/2,w/n-.04,.025,h-.04)
        for u in [w*(i/n-.5) for i in range(n+1)]:box(dark,u,-.081,h/2,.06,.095,h)
        for t in [0,h*.77,h]:box(dark,0,-.08,t,w+.05,.10,.057)
        if deep:
            for s in [-1,1]:box(cream,s*(w/2+.086),-.09,h*.5,.17,.34,h+.17)
            box(cream,0,-.14,h+.10,w+.42,.42,.2)
            box(shadow,0,-.12,-.08,w+.33,.38,.16)
def rail(x,y,z,w,h=1.18):
    box(railing,x,y,z+h,w,.082,.068)
    box(railing,x,y,z+.13,w,.04,.05)
    for a in row(round(w/.126),w,x):box(railing,a,y,z+h*.51,.026,.029,h*.91)
    for a in row(1+int(w/1.4),w,x):box(railing,a,y,z+h*.50,.06,.06,h)
def wall(x,y,rot,L,n,mode='front',levels=4):
    with at(x,y,rot):
        span=L/n
        for f in range(levels):
            b=.18+f*H
            m=granite if not f else (cream if f==levels-1 else peach)
            box(m,0,.05,b+H/2,L,.12,H)
            if f in [0,2]:box(cream if f else granite,0,-.115,b+H-.045,L+.22,.33,.23)
            if mode=='end':
                win(0,-.01,b+.90,1.62,2.49,2,True)
                if f>0:
                    for a in [-1.15,1.15]:box(cream,a,-.09,b+H/2,.12,.17,H)
                continue
            for i,a in enumerate(row(n,L)):
                w=span*(.66 if mode=='front' else .58)
                if mode=='hall':w=span*.77
                if n==12 and i in [2,7]:continue
                win(a,-.02,b+.97,w,2.49,3 if w<4 else 4,True)
                if f and mode!='hall':
                    box(cool,a,-.05,b+.42,w,.1,.74)
                    for j in range(7):box(seam,a,-.137,b+.11+.105*j,w,.085,.034)
                if f and i%2==0:
                    for s in (-1,1):box(cream,a+s*(span/2-.057),-.12,b+H/2,.125,.22,H-.08)
def gallery(x,y,rot,L,n,levels=4,depth=2.68):
    with at(x,y,rot):
        span=L/n
        for f in range(levels):
            b=.18+f*H
            m=granite if f==0 else (peach if f<3 else cream)
            box(cream,0,depth*.5,b-.09,L,depth+.13,.24)
            box(cream if f else granite,0,0,b+H-.29,L+.15,.44,.61)
            box(shadow,0,-.24,b+H-.053,L+.26,.1,.102)
            box(cool,0,depth*.55,b+H-.215,L,depth,.11)
            box(cream,0,depth+.08,b+H/2,L,.22,H)
            for j,a in enumerate(row(n,L)):
                win(a+.57,depth-.05,b+1.18,span*.53,1.9,4)
                box(wood,a-span*.32,depth-.035,b+1.29,1.25,.11,2.57)
                win(a-span*.32,depth-.11,b+1.28,.92,1.05,2)
                box(ivory,a,depth*.47,b+H-.31,1.2,.2,.06)
                if f:
                    rail(a,0,b,span-.52)
                    for t in [a-span*.23,a+span*.23]:
                        box(peach,t,-.21,b+.91,1.02,.4,.28)
                        box(wood,t,-.21,b+1.04,1.09,.43,.048)
                        for p in row(8,.99,t):box(pine,p,-.21,b+1.11,.122,.31,rf(.08,.26))
            for j in range(n+1):
                a=(span*j-L/2)*.984
                box(m,a,0,b+H/2,1.26,.9,H)
                if f:
                    for s in [-1,1]:box(cream,a+s*.57,-.49,b+H/2,.117,.13,H)
                else:box(granite,a,0,b+H-.22,1.19,1.12,.43)
def stairs(x,y,r,l,z=.18):
    with at(x,y,r):
        for j in range(2):box(stone,0,-.38+j*.32,(j+1)*z/4,l-.42*j,1.02-.46*j,(j+1)*z/2)
def north_building():
    with part('行政楼  ·  北立面与通高门廊',admin,.018):
        # Western corner is open at the lower two levels.
        box(cream,-37.95,11,8.29,42.1,18,16.36)
        box(peach,-13.33,11,12.38,7.23,17.96,8.25)
        for v,r in [(2,0),(20,pi)]:
            wall(-38,v,r,42,10)
            with at(-13.4,v,r):
                for f in (2,3):
                    b=.18+f*H
                    box(peach if f==2 else cream,0,-.02,b+2.05,7.3,.16,4.1)
                    for u in [-3.54,3.54]:box(cream,u,-.15,b+2.05,.21,.22,4.1)
                    for h in [0,4.03]:box(cream,0,-.135,b+h,7.32,.3,.17)
        wall(-59,11,-pi/2,18,4)
        with at(-16.88,11,pi/2):
            box(granite,0,0,2.12,18,.24,4.24)
            box(peach,0,0,6.27,18,.24,4.12)
            for a in [-5.82,0,5.82]:win(a,-.14,5.2,1.86,2.01,2)
        with at(-9.7,11,pi/2):
            for i,a in enumerate([-8.58,-2.8,2.8,8.58]):
                box(granite,a,0,2.22,1.28,1.3,4.45)
                box(granite,a,0,4.31,1.59,1.61,.46)
                box(peach,a,0,8.39,1.14,1.15,7.92)
                for u in [a-.52,a+.52]:box(cream,u,-.6,8.39,.125,.14,7.92)
            for f in [2,3]:
                b=f*H+.18
                box(peach if f==2 else cream,0,-.04,b+H/2,18,.19,H)
                box(cream,0,-.23,b,18.2,.52,.22)
                win(0,-.14,b+.84,1.91,2.6,2,True)
                for a in [-3,3]:box(cream,a,-.19,b+2,.17,.2,H)
                if f==3:
                    for s in [-1,1]:box(cream,5.09*s,-.17,b+2.18,7.84,.28,.119)
            for u in [-5.86,0,5.86]:
                box(cream,u,3.49,8.03,.29,7.06,.51)
                box(wood,u,7.08,1.67,2.95,.31,3.12)
                for t in [-.634,.634]:win(u+t,6.89,.36,1.13,2.63,1)
            box(cream,0,3.32,8.29,18,7.4,.32)
            for a in row(3,17):
                box(cream,a,3.4,8,5.88,7.6,.4)
                rod(iron,(a,3.4,7.8),(a,3.4,7.1),.045)
                for i in range(3):
                    with at(a,3.4,i*tau/3):box(iron,.47,0,7.1,.94,.14,.044)
            box(granite,0,3.36,.06,18,7.72,.24)
            for a in [-9,9]:
                for h in [4.3,8.36,12.4]:box(cream,a,3.25,h,.41,7.35,.18)
        stairs(-9.5,11,pi/2,16)
        for v in [1.83,20.18]:
            for x in [-16.85,-10.06]:
                box(granite,x,v,2.205,1.38,.54,4.4)
                box(granite,x,v,4.31,1.65,.69,.46)
                box(peach,x,v,8.39,1.14,.47,7.92)
                for u in [-.53,.53]:box(cream,x+u,v-.26,8.39,.133,.14,7.92)
    with part('行政楼  ·  青灰四坡屋面',admin):hip(-34.35,11,49.3,18,E,3.22,1.12)
def architecture():
    with at(0,3.6):north_building()
    with part('行政楼  ·  过庭连楼',admin):
        box(peach,-31.3,26.75,10.38,9.35,6.53,12.22)
        for x,r in [(-26.62,pi/2),(-35.98,-pi/2)]:
            wall(x,26.75,r,6.5,2,'hall')
            for y in [24.2,29]:box(granite,x,y,2,1,1,4.35)
        hip(-31.3,25,9.4,16,E,2.18)
    for k,y in enumerate([36,69.5,103]):
        g=f'0{k+3}  第{"一二三"[k]}排教学楼'
        with part('教室  ·  南向采光窗与空调百叶',g):
            box(cream,-23.6,y+1.38,8.32,42.8,9.2,16.33)
            wall(-23.6,y+6,pi,42.8,12)
            wall(-2.2,y+1.35,pi/2,9.28,2)
            if k==2:wall(-52,y+6,pi,14,3)
        with part('外廊  ·  花箱与栏杆',g):gallery(-23.6,y-6,0,42.8,6)
        with part('西端楼梯间  ·  转角玻璃与实墙',g,.012):
            with at(-1.08,y-1.36):
                box(granite,0,0,2.12,4.92,10.1,4.24)
                box(peach,0,0,8.34,4.81,9.98,8.2)
                box(cream,0,0,14.69,4.84,10,4.64)
                for z,w,d,h in [(4.26,5.07,10.24,.33),(12.45,5.02,10.18,.27),(16.9,5.11,10.28,.32),(17.22,5.51,10.68,.33),(17.48,5.83,11,.19)]:
                    box(granite if z<5 else cream,0,0,z,w,d,h)
                for a in [-4.91,4.89]:
                    box(cream,2.45,a,8.38,.17,.25,7.94)
                for a in [-2.37,2.37]:
                    box(cream,a,-5,8.38,.19,.14,7.94)
                box(felt,0,0,17.56,5.36,10.39,.09)
                frame(cream,0,0,5.5,10.51,17.65,.24,.18)
                box(dark,1.78,4.21,8.85,2.1,2.45,14.66)
                for xx,yy,r,l in [(2.85,4.21,pi/2,2.46),(1.8,5.46,pi,2.12),(.71,5.23,-pi/2,.46),(2.63,2.97,0,.43)]:
                    with at(xx,yy,r):
                        box(blue,0,0,8.85,l,.071,14.61)
                        n=max(1,round(l/.69))
                        for a in range(n+1):box(dark,l*(a/n-.5),-.064,8.85,.059,.092,14.69)
                        for j in range(15):box(dark,0,-.07,1.53+1.044*j,l+.04,.097,.065)
        with part('南立面  ·  内凹阳台与挑檐',g,.01):
            for a in [-11.13,-28.95]:
                with at(a,y+6,pi):
                    box(granite,0,-.55,2.17,4.47,1.22,4.31)
                    win(0,-1.17,1.13,2.81,2.37,3)
                    box(cream,0,-.3,10.5,4.14,.64,12.39)
                    for s in [-1,1]:
                        box(cream,s*1.84,-.94,10.45,.52,1.47,12.42)
                        box(peach,s*1.88,-1.7,8.35,.24,.062,7.77)
                    for f in [1,2,3]:
                        b=.18+f*H
                        box(cream,0,-.99,b,4.31,1.59,.268)
                        box(shadow,0,-1.83,b+.058,4.38,.14,.105)
                        box(wood,0,-.7,b+1.51,1.4,.18,2.75)
                        box(red,0,-.825,b+1.5,1.23,.079,2.62)
                        rail(0,-1.61,b+.076,3.19,1.16)
                    box(cream,0,-.85,16.63,4.49,2.09,.5)
                    box(dark,0,.16,17.15,3.69,2.91,1.21)
                    for t in [-1.82,0,1.82]:box(cream,t,-1.31,17.23,.181,.31,1.09)
                    for z,w,d in [(17.64,4,3.35),(17.81,4.39,3.71),(18.01,4.76,4)]:
                        box(cream,0,.13,z,w,d,.201)
        with part('四坡瓦屋面',g):hip(-28.5,y,52.5,12,E,2.52,.97)
    with part('综合楼  ·  东外墙与临院连廊',east):
        box(cream,-53.4,69.5,8.3,11.2,79,16.4)
        wall(-59,69.5,-pi/2,79,19)
        wall(-52,30,0,14,3)
        for y in [52.75,86.25]:
            gallery(-45,y,pi/2,21.5,3,depth=2.81)
            if y>70:continue
            with at(-45,y,pi/2):
                box(granite,0,.15,2.13,21.5,.44,4.19)
                for a in [-6.8,6.8]:win(a,-.18,.44,5.12,3.23,4,True)
                win(0,-.28,.18,5.67,3.92,4)
                for a in [-6.9,0,6.9]:
                    box(peach,a,-.14,6.27,6.9,.32,4.03)
                    win(a,-.34,4.71,4.8,3.16,4,True)
                box(cream,0,-.4,8.48,21.4,.84,.38)
                rail(0,-.56,8.66,21.2,.88)
                for a in row(114,21):
                    h=rf(.07,.95);box(pine,a,-.86,8.84-h/2,.177,.12,h)
    with part('综合楼  ·  通长屋脊',east):hip(-52,69.5,14,79,E,2.78,1)
    for y in [52.75,86.25]:
        with part('西连廊  ·  过街门洞',east,.026):
            for x in [-7.45,-3.2]:
                for v in [-9.9,-3.34,3.34,9.9]:
                    box(granite,x,y+v,2.17,1.46,1.65,4.34)
                    box(granite,x,y+v,4,1.65,1.83,.4)
                box(granite,x,y,4.46,.88,22,1.03)
            hip(-5.32,y,5.13,22,4.89,1.23,.52)
            box(granite,-5.32,y,5.24,6.58,8.36,3.18)
            hip(-5.32,y,6.68,8.52,6.94,1.68,.85)
            for a in [-8.05,-2.56]:
                for b in [-3.37,3.37]:
                    box(granite,a,y+b,2.2,1.68,1.58,4.42)
                    box(granite,a,y+b,.33,1.94,1.93,.64)
    with part('餐厅  ·  设备平台',gym):
        box(granite,64.8,100.8,6.21,23.6,21,12.42)
        for x,v,r,l in sides(64.8,100.8,23.6,21):wall(x,v,r,l,5,'hall',3)
        hip(64.8,100.8,23.6,21,12.65,1.78,.85,cream,.61)
        for a in row(4,12,64):
            box(alu,a,103,15.04,2,2.4,1.28)
            disk(dark,a,103,15.69,.69)
            for i in range(7):box(alu,a,103-.6+i*.2,15.725,1.31,.04,.035)
    with part('体育馆  ·  高侧窗与屋顶天窗',gym):
        box(peach,31.85,100.8,7.21,41.9,21,14.42)
        for x,v,r,l in sides(31.85,100.8,41.9,21):
            with at(x,v,r):
                box(granite,0,0,4.72,l,.34,9.44)
                box(cream,0,0,12.53,l+.1,.32,3.78)
                n=3 if l<30 else 6
                for a in row(n,l):
                    box(cream,a-3.16,-.21,7,.52,.57,14)
                    win(a,-.19,11.09,5.01,2.54,4,True)
                    win(a,-.21,.71,4.8,2.71,4)
                    for t in [-1.26,0,1.26]:win(a+t,-.18,5.13,.92,4.33,1,True)
                if r==0:
                    box(granite,0,-.39,5.14,26.1,.52,10.23)
                    for a in [-8.26,0,8.26]:
                        win(a,-.66,.15,7.05,3.98,6)
                        for t in row(4,7.36,a):
                            win(t,-.68,4.88,1.18,4.16,1,True)
                            box(granite,t,-.97,4.78,1.44,.57,.17)
                        for s in [-1,1]:box(granite,a+s*3.98,-.78,5.12,.69,.91,10.24)
                    box(cream,0,-.72,10.32,26.45,1.27,.38)
                box(cream,0,-.24,9.66,l,.5,.29)
        hip(31.85,100.8,41.9,21,14.59,1.96,.88,cream,.62)
        for a in [23.5,31.85,40.2]:
            box(cool,a,100.8,16.71,3.62,8.31,.38)
            for p in row(8,8,100.8):box(blue,a,p,16.96,3.41,.93,.17)

