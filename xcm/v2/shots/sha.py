"""Moving currents of purple ink and the ink-wash bestiary."""
from math import sin, cos, pi
from random import Random
from .reed import (K, W, at, blade, ease, fill, grad, line, loaded, mist, orb,
                   phase, shape, sheet, spray, wash)
from ..characters.nian import beast


def _pagoda(c,x,y,s,color,angle=0):
    at(c,x,y,s,angle)
    for i in range(4):
        r = 72-i*13
        h = -i*27
        line(c,[(-.6*r,h),(-.6*r,h-26),(.6*r,h-26),(.6*r,h)],6,color)
        line(c,[(-.55*r,h-14),(.55*r,h-14)],17,color,183)
        shape(c,(-r,h-36,-r,h-30,-r*.62,h-28,0,h-55,.62*r,h-28,r,h-30,r,h-36,
                 r,h-14,-r,h-14,-r,h-36),color)
        line(c,[(-.8*r,h+2),(.8*r,h+2)],4,color)
    line(c,[(0,-120),(0,-171)],3,color)
    c.restore()


def _aftermath(c,n):
    grad(c,[0xf1edea,0xa59c9d,0x342f37])
    wash(c, 7, K, 74)
    delta = (n-788)*2.1
    rng = Random(188)
    for i in range(6):
        _pagoda(c, 80+225*i-delta,335,.47,0x5d595b,rng.uniform(-42,42))
    for i in range(67):
        x = rng.uniform(-90,1560)-delta
        y = rng.uniform(273,482)
        s = (y-245)*.004
        at(c,x,y,s,rng.uniform(-40,40))
        blade(c,-5,32,1,-43,2,-179,12)
        line(c,[(-22,-125),(24,-122)],5)
        blade(c,-142,39,-70,-25,77,-5,28,K,147)
        c.restore()
    for i in range(12):
        x = 730+rng.uniform(-280,280)-delta
        blade(c,x-186,405+i*7,x,421+i*7,x+322,418+i*8,13,0x991525,163)
    at(c,784-delta,396)
    shape(c,(-178,18,-135,-27,-107,-32,-61,-38,23,-116,44,8,169,9,
             114,22,-28,35,-178,18),0x302f36,255,3)
    shape(c,(-65,-39,22,-53,79,42,218,36,104,65,15,46,-65,-39),0x951720)
    line(c,[(-120,19),(-104,-3),(-73,-14),(-48,-39)],5)
    c.restore()
    for i in (0,1):
        at(c,1016+157*i-1.6*delta,542,1.15-i*.43,18)
        line(c,[(0,54),(0,-356)],27)
        line(c,[(0,-200),(0,-355)],12,0x302e34)
        line(c,[(-54,-224),(54,-255)],27)
        for j in range(7):
            line(c,[(-11,-266-j*10),(10,-280-j*10)],2,0x6b6868)
        spray(c,4,2,-104,22,54,66,4)
        c.restore()
    mist(c,130,526,333,263,K,250)
    spray(c,8,649,374,429,79,521,5)
    # Flow along broad, uneven S curves, each filament with a different phase.
    for i in range(2):
        for j in range(6):
            path = []
            for k in range(56):
                u=k/55
                f=16*u-n*.172+i*2+j*.21
                x=89+581*i+640*u+60*sin(f)-delta+j*19
                y=464-u*(587+i*211)+56*sin(f*1.45)+10*cos(f*4+u*11)
                path.append((x,y,13+7*sin(f*1.3)))
            loaded(c,path,0x453041 if j%2 else K,159-j*13,6+j,16)
        spray(c,52+i,371+i*576,147,119,119,510,4,K,132)
    wash(c,15,W,46,-220-delta,-95)
    if n>853:
        sheet(c,0x524b48,int(188*ease(n,853,861)))


def _maelstrom(c,n):
    u = ease(n,862,920)
    fall = ease(n,930,950)
    grad(c,[0x242227,0x59504f,0xb3a8a0])
    wash(c, 12, K, 57)
    at(c,677,287-241*fall,1.19,-34+46*(1-u),1-.26*u-.57*fall)
    for i in range(5):
        for j in range(3):
            path = []
            for k in range(104):
                p = k/103
                r = (1-p)**1.15*821+(1-u)*114
                a = i*2*pi/5+(n-898)*.027 - p*(1+10*u) + .046*sin(p*21+j*.21+n*.031)
                wiggle = (1-u)*61*cos(p*37+j*.15-n*.29)+8*sin(p*71+i*2+n*.12)+6*cos(p*44+j*.4)
                q = r+wiggle+j*19+7*sin(p*59+i*2.1+n*.04)
                path.append((q*cos(a),q*sin(a),10+28*sin(p*14+j)**2+10*(1-p)))
            if j==2:
                path = [(x,y,5+6*sin(k*.26)**2) for k,(x,y,w) in enumerate(path)]
            loaded(c,path,0x591886 if j==2 else 0x050305,107 if j==2 else 227,4+i+j,16)
            spray(c,21+i+j,path[53][0],path[53][1],98,81,239,6)
    spray(c,45,0,0,490,248,677,5)
    c.restore()
    if n>941:
        at(c,734,-120+387*phase(n,941,959),1.6)
        for d in (-1,1):
            shape(c,(0,-464,d*123,-252,d*104,-147,d*59,-13,
                     d*19,6,d*0,-6,0,-464),K)
            for j in range(4):
                blade(c,d*(33+j*17),-34,d*(59+j*26),33,d*(17+j*13),66-j*8,19)
        c.restore()


def _lion(c,t,reveal):
    shape(c,(-33,36,-74,75,-40,217,-140,259,-89,267,-5,194,22,178,
             72,202,67,229,157,271,221,222,152,166,146,92,
             123,36,73,12,41,-4),0x564b4a,255,5)
    shape(c,(64,3,253,88,238,-149,125,-107,
             250,-175,278,118,54,32),0x494143,177)
    for j in range(5):
        blade(c,35,45,-14,97+j*9,-79,138+j*10,6,0xe7c5b2,134)
    spray(c,32,0,124,65,49,123,5,W,169)
    at(c,0,0,1,11*cos(t))
    for k in range(11):
        angle = k*26-137
        at(c,17,0,1,angle)
        shape(c,(-79,-68,-88,-132,23,-83,37,-166,98,-132,87,-17,0,-16,
                 24,-79,-57,-17,-79,-68),K)
        blade(c,-68,-64,-15,-57,45,-130,41,0xae7266 if reveal else 0x38333a,186)
        blade(c,-53,-54,-12,-48,36,-110,6,W,130 if reveal else 30)
        if reveal:
            shape(c,(-42,-69,12,-37,27,-118,-4,-93,-32,-74,34,-69,42,-134),
                  0xc88e81,203,-8)
            blade(c,33,-66,58,-83,42,-128,7,W,198)
        spray(c,24+k,0,-106,28,25,58,4,K,236)
        c.restore()
    shape(c,(-90,3,-122,-67,-57,-105,-9,-80,49,-101,55,8,19,37,
             -26,69,-74,65,-90,3),0x383236 if reveal else K)
    for side in (-1,1):
        x=-39+29*side
        blade(c,x-18*side,-4,x-6*side,-63,x+41*side,-82,29,0x958d8d)
        blade(c,x-21*side,5,x,-6,x+29*side,-29,12,0xf2382c)
        orb(c,x,-7,3,5,0xffc968)
        blade(c,x-16*side,-4,x-5*side,-30,x+36*side,-34,8)
    orb(c,-46,14,24,11)
    orb(c,-53,11,5,2,0xdfcfc6)
    h=54+28*cos(t)
    shape(c,(-93,16,-60,48,-22,18,23,12,2,27,-29,h+16,-80,h,
             -96,55,-72,41,-93,16),0x261419,255,4)
    for i in range(8):
        x = -87+i*13
        y = 24+9*sin(i*.58)
        fill(c,[(x,y),(x+10,y-2),(x+4,y+(23 if i%5==0 else 13))],W,238)
    shape(c,(-85,h,-54,h+6,-27,h-29,10,h-42,-8,h+7,-76,h+25,-85,h),0xc5b8b4)
    c.restore()


def _calamity(c,n):
    wide = ease(n,995,1048)
    x=625+346*ease(n,993,1014)-469*ease(n,1014,1085)
    y=213+178*wide
    grad(c,[0x302e32,0xbbb1ab,0xebe5e1,0xb5aeaf])
    wash(c,19,0x4d474b,101)
    for j in range(5):
        _pagoda(c,118+j*311-186*wide,558-53*sin(j),1.22-.62*wide,0x514b4e,25*sin(j-1))
    if n<970:
        t = phase(n,957,970)
        for j in range(4):
            loaded(c,[(660+664*cos(k*.04+j*1.41+3*t),
                       51+458*sin(k*.04+j*1.41+3*t),58*sin(k*.041)**2) for k in range(74)],K,238,8)
        spray(c,42,646,194,422,221,315,5)
        mist(c,697,352,734,558,W,170)
    if n>964:
        z = .51+.98*ease(n,966,977)-.91*wide
        at(c,x,y,z)
        _lion(c,(n-981)*.148,n>977)
        spray(c,82,-35,124,166,109,108,16,K,132)
        c.restore()
    if 1011<n<1044:
        q=phase(n,1011,1044)
        x2=-800+2967*q
        mist(c,x2,260,1164,789,0x918887,231)
        _pagoda(c,x2,1021,9,0x736e70,-17)
        mist(c,x2,270,1056,800,0xb2a7a6,234)
    if n>1031:
        _bestiary(c,n)
    mist(c,640,656,970,372,W,188)
    if n>1080:
        at(c,700,550,.24)
        beast(c,0,667-540*ease(n,1080,1106),1,
              t=n/30,tilt=-12,side=-1,openjaw=.4)
        c.restore()


def _bestiary(c,n):
    # Three red-eyed shadows behind the temple and the dragon.
    u = ease(n,1045,1093)
    for j in range(3):
        x=514+j*224
        at(c,x,-59+151*u,1,-20*(j-1))
        a=int(222*u)
        for d in (-1,1):
            blade(c,0,70,121*d,15,103*d,-218,118,0x28252a,a)
            blade(c,0,38,d*71,-29,d*195,-49,28,0x28252a,a)
            blade(c,d*8,21,d*25,1,d*50,-9,10,0xb22c20,a)
        line(c,[(-28,45),(-15,58),(-10,47),(0,62),(9,49),(16,58),(25,47)],6,0x242125,a)
        for j2 in (-1,1):
            for i in range(6):
                blade(c,0,65,61*j2,-6,i*27*j2,-91,27,K,a*.58)
        c.restore()
    at(c,271,241,2.84-2.08*ease(n,1031,1061))
    # Colossus and a crown of skulls.
    shape(c,(-51,42,-183,71,-88,126,-125,161,-185,198,-173,208,-175,261,
             -78,285,-64,191,0,178,61,190,3,246,99,269,
             157,264,138,147,63,103,82,58,31,42,-51,42),0x353035)
    orb(c,-24,21,38,46,K)
    orb(c,-20,33,20,25,0xb59871)
    for s in (-1,1):
        x=s*128
        line(c,[(s*43,86),(x,78),(x*1.48,-72)],44,K)
        orb(c,x,78,38,33,0x242024)
        for i in range(3):
            from .origins import _skull
            _skull(c,x*1.44+i*7,-74-i*52,1.1+i*.35,23*s,
                   0x3c3539 if s<0 else 0xd0c7c6)
        blade(c,-20,72,56*s,34,47*s,-32,23)
    c.restore()
    wash(c,8,0x272327,72,-245,-237)
    mist(c,462,491,746,340,W,145)
    at(c,778,260,.77)
    for s in (-1,1):
        bend = sin((n-1051)*.067)*68
        for i in range(13):
            blade(c,s*7,-22,s*(84+i*4),-89+bend,
                  s*(107+i*14),16-i*9+bend,23,0x28252a,int(210*u))
    orb(c,0,-6,19,33,K,int(242*u))
    c.restore()
    if n>=1060:
        x = 1286-295*ease(n,1060,1092)
        at(c,x,219+17*sin(n*.13),1)
        shape(c,(-5,5,98,-197,158,177,234,72,270,12,343,16,283,159,
                 289,54,258,218,156,149,70,88,126,-100,8,34),K)
        blade(c,19,-58,111,-77,163,155,26,0xb2ceca)
        for j in range(6):
            blade(c,30,-5,21+j*11,-76,-60+22*j,-119,14)
        shape(c,(34,-32,-31,-46,-32,32,-73,25,-52,71,21,21,64,-20),K)
        blade(c,6,-14,-22,-13,-31,-2,10,0x7cd5cd)
        for j in range(9):
            blade(c,46+5*j,-62+j*16,91+3*j,-60+j*15,
                  94+j*5,-32+j*14,5,0xc6d5cf,131)
        c.restore()
    for j in range(9):
        x = (j*143+64)%1280
        y = 490+27*sin(j*3.4)
        _pagoda(c,x,y,.38+.19*cos(j*33),0x2d272b,-28*sin(j))
        for k in range(4):
            blade(c,x-94+k*22,y+129,x+24,y-33,x+143-k*23,y+124,32,K,148)
        spray(c,101+j,x,y-11,93,47,155,5)


def disaster(c,n):
    if n<861:
        _aftermath(c,n)
    elif n<959:
        _maelstrom(c,n)
    else:
        _calamity(c,n)
