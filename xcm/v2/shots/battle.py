"""The encampments, clash and duel, staged in increasingly tight planes."""
from random import Random
from math import sin, cos
from functools import lru_cache
from xcm.engine import canvas as sk

from .reed import (K, W, at, blade, ease, fill, grad, line, mist, orb,
                   phase, shape, sheet, spray, wash)

RED, GREEN, REDMAIL, SCALE = 0x8e2830,0x226b70,0x9b7974,0x8a9999


@lru_cache(1)
def _armies():
    board = sk.Surface(2000,920)
    c = board.getCanvas()
    c.scale(1.5,1.5)
    rng = Random(419)
    for sign in (-1,1):
        at(c,664,300,sign,0,sign)
        for i in range(320):
            x = rng.gauss(54,328)
            y = rng.uniform(38,268)-x*.48
            s = rng.uniform(.35,1.5)
            m = K if i%6 else (RED if sign>0 else GREEN)
            blade(c,x,y,x+42*s,y+33*s,x+158*s,y+126*s,41*s,K,rng.randint(16,58))
            blade(c,x-10,y-20,x+27,y+50,x+52,y+60,14,K,93)
            orb(c,x,y,7*s,13*s,K,144)
            line(c,[(x,y),(x-24*s,y-33*s)],1,K,220)
            fill(c,[(x-24*s,y-33*s),(x-20*s,y-19*s),(x-7*s,y-21*s)],m,218)
            spray(c,52+i,x,y,32,24,15,4,m,157)
        c.restore()
    return board.makeImageSnapshot()


def _stampede(c,n):
    s = 1.53-.54*ease(n,512,558)
    grad(c,[0x8f8a8d,0xd6d2d0,0xc4c1c0])
    wash(c,73,K,80)
    for i in range(4):
        q = s*(1+.038*i*(1-phase(n,518,553)))
        c.drawImageRect(_armies(),sk.Rect.MakeXYWH(640-665*q,270-305*q,1330*q,610*q),
                        None,sk.Paint(Alphaf=(.59 if not i else .27)))
    wash(c,9,W,62,-250,-170)
    mist(c,627,248,872,680,W,252*(1-ease(n,508,534)))
    if n < 528:
        from .origins import _petal
        _petal(c,431-28*(n-512),124-4*(n-512),1.87,147-5*(n-512),163)


def _rider(c,x,y,s,n,side):
    at(c,x,y,side*s,0,s)
    col = RED if side>0 else GREEN
    j = n*.28+x*.12
    legs = 32*sin(j)
    for k in range(4):
        a,b = (-30 if k<2 else 25),(-1 if k%2 else 1)
        line(c,[(a,3),(a+legs*a*.022,26),(a+legs*b,52),(a+legs*b+8,54)],7,K,209)
    shape(c,(-38,-10,-19,-9,12,-21,25,-34,36,-56,58,-46,64,-30,
             42,-34,46,-27,38,-9,29,17,-27,16,-40,7,-64,-19,-68,9,-81,8,
             -60,-22,-53,-9,-38,-10),K,203)
    blade(c,-36,-8,-59,-21,-86,16,9)
    blade(c,-12,-6,-14,-30,3,-48,24,K,240)
    orb(c,3,-42,8,10)
    line(c,[(1,-37),(13,-20),(34,-36)],4)
    line(c,[(-39,-121),(5,-27),(21,-14)],2)
    r=12*sin(n*.31+x*.017)
    shape(c,(-39,-121,-68,-130,-81,-105+r,-128,-126+r,
             -89,-92+r,-78,-119,-62,-98,-51,-88,-42,-93,-26,-92),col,205)
    blade(c,-42,-115,-65,-84-r,-151,-111+r,12,col,163)
    for k in range(5):
        blade(c,-43,-112+k,-84,-99,-132-k*8,-131+4*k+r,2,col,195)
    blade(c,-37,0,-150,-2,-208,25,30,K,90)
    c.restore()


def _face(c,x,y,s,side,turn,chief=False):
    """Two opera masks with an arched crest and carmine eyes."""
    at(c,x,y,s*side,turn,s)
    if chief:
        shape(c,(-11,-43,-60,-52,-39,23,-53,33,-64,-48,-68,-70,-11,-43))
        shape(c,(-40,-25,-94,-62,-71,-138,-35,-126,-2,-146,36,-101,2,-79,
                 14,-107,-31,-101,-28,-71),K)
        blade(c,-39,-51,-95,-120,-202,-104,9)
    orb(c,-8,-7,52,65,0xbbb8bb)
    orb(c,-8,-7,52,65,K,255,3)
    shape(c,(-42,-8,-48,-27,-36,-43,-17,-51,23,-47,42,-23,37,-4,
             43,2,47,11,40,12,44,31,26,51,13,50,-21,44,-23,24,-32,20,
             -48,26,-60,-16,-42,-8),W,255,2)
    shape(c,(-26,-25,-15,-19,-4,-32,26,-17,45,-27,38,34,24,18,
             4,14,-16,17,-26,-25),0xb44340,174)
    mist(c,-8,7,32,25,0xbb2423,74)
    for j in range(3):
        blade(c,-22+j*5,9+j*3,-9+j*8,3+j*4,3+j*6,9+j*4,1.8,K,128)
    for u in (-4,27):
        orb(c,u,-4,10 if u<0 else 6,4,W)
        orb(c,u+3,-4,3,4)
    shape(c,(-27,-26,-7,-27,-14,-6,17,-6,10,-2,-5,0,-14,-3))
    blade(c,22,-6,27,-23,38,-26,7)
    line(c,[(18,-2),(23,9),(16,8)],1.8)
    shape(c,(6,25,13,10,23,25,35,19,31,30,23,30,6,25),K)
    blade(c,-43,0,-44,-14,-33,10,2)
    if chief:
        shape(c,(-30,23,-12,36,28,39,40,25,33,39,43,74,8,93,
                 14,77,-42,51,-30,23))
        shape(c,(17,15,-2,5,-9,30,-28,14,-22,47,12,19,17,15))
        blade(c,18,15,43,30,52,11,5)
    else:
        for j in range(4):
            orb(c,-49+30*j,-53+2*(j-2)**2,13,14,K)
        shape(c,(-24,-68,-11,-97,12,-92,7,-72),W,255,2)
    c.restore()


def _fighter(c,x,y,s,side,chief,turn):
    col = SCALE if side<0 else REDMAIL
    at(c,x,y,side*s,0,s)
    shape(c,(-15,53,-92,29,-150,88,-127,150,-111,211,-174,218,-176,272,
             -72,263,13,274,33,224,4,156,46,70,-15,53),0xc9c6c7,255,5)
    shape(c,(-17,59,-156,18,-127,182,-59,179,8,193,28,153,20,103),col,215,4)
    blade(c,-103,109,-73,166,4,128,12,K,133)
    for i in range(5):
        for j in range(4):
            x,y=-44+j*11-i*4,92+i*11+3*j
            shape(c,(x,y,x+2,y+8,x+9,y+8,x+11,y),K,103,-1.4)
    blade(c,-139,76,-109,38,-69,54,10,W,135)
    line(c,[(-111,196),(-62,210),(17,182)],22,K)
    line(c,[(-111,196),(-62,210),(17,182)],13,0x706e74)
    orb(c,-12,191,13,17,K)
    orb(c,-12,191,8,12,col)
    shape(c,(-146,115,-170,24,-75,0,-54,76,-67,94,-107,123,-146,115),col,255,5)
    for j in range(3):
        blade(c,-141,102-8*j,-104,104-7*j,-62,65-7*j,3,K)
    _face(c,0,0,1,1,side*turn,chief)
    c.restore()


def _arm(c,x,y,u,v,w,h,s,col):
    for width,k in ((45,K),(38,col)):
        line(c,[(x,y),(u,v),(w,h)],s*width,k)
    blade(c,x,y-4*s,(x+u)/2,(y+v)/2-15*s,u,v,15*s,W,162)
    blade(c,u,v-6*s,(w+u)/2,(h+v)/2-10*s,w,h,18*s,W,144)
    for i in range(4):
        t = i*.12+.17
        p,q = u+t*(w-u),v+t*(h-v)
        d = max(1, ((w-u)**2+(h-v)**2)**.5)
        a,b = (v-h)*17*s/d,(w-u)*17*s/d
        line(c,[(p-a,q-b),(p,q+3*s),(p+a,q+b)],1.8*s,K)
    orb(c,w,h,s*17,s*16,W)
    orb(c,w,h,s*17,s*16,K,255,s*2.5)
    for j in range(4):
        blade(c,w-13*s,h+(-11+j*7)*s,w+2*s,h+(-13+j*7)*s,w+10*s,h+(-5+j*7)*s,2*s)


def _sabre(c,x,y,s,angle):
    at(c,x,y,s,angle)
    shape(c,(-9,-30,-3,-123,-24,-199,-48,-258,1,-219,28,-91,16,-28),W,255,3)
    blade(c,-6,-32,-2,-111,-30,-219,4,0x7d7676)
    line(c,[(-26,-31),(29,-31)],11)
    line(c,[(1,-29),(5,62)],14)
    for j in range(7):
        line(c,[(-3,-18+j*12),(9,-16+j*12)],1,W)
    c.restore()


def _meeting(c,n):
    grad(c,[0x807b7b,0xf5eeee,0x484349])
    wash(c,18,W,79)
    for side in (-1,1):
        for i in range(13):
            p = ((i*9+(n-557)*.48+side*3)%119)/119
            _rider(c,640-side*(80+527*p**2),222+93*p+32*cos(i*45+side),
                   .21+(1.57+.27*sin(i*87))*p**2,n,side)
    wash(c,75,0xe8e1df,100)
    spray(c,22,668,351,392,50,346,4,W,214)
    mist(c,650,310,650,131,W,185)
    for rank in range(3):
        close = phase(n,566+rank*16,577+rank*16)
        if not close:
            continue
        z = (.92,1.44,2.25)[rank]
        for sign in (1,-1):
            col = REDMAIL if sign>0 else SCALE
            x = 640-sign*(135+92*rank+580*(1-close)**2)
            y = 199-rank*35+15*sin(.23*n)
            _fighter(c,x,y,z,sign,rank==2 and sign<0,sign*13)
            a,b = x+sign*103*z,y+z*(118-18*rank)
            if rank==0 and sign<0:
                orb(c,a,b,78,137,0x898487)
                for w in (26,61,75):
                    orb(c,a,b,w,w*1.7,K,231,5)
            elif rank==2:
                u = ease(n,626,645)
                a,b = x+sign*(290-142*u),y+z*(46+71*u)
                _sabre(c,a,b,z,(-46+52*u) if sign>0 else (-59-45*u))
                _arm(c,x-sign*56*z,y+97*z,x+sign*29*z,y+132*z,a,b,z,col)
            else:
                _arm(c,x-sign*54*z,y+97*z,x+sign*39*z,y+151*z,a,b,z,col)
                line(c,[(x-sign*117*z,y+212*z),(a+320*sign,b-163)],17)
                line(c,[(x-sign*117*z,y+212*z),(a+320*sign,b-163)],10,0xb8adaa)
                blade(c,a+246*sign,b-118,a+378*sign,b-137,a+516*sign,b-252,49,W)
        if 576+rank*17<=n<584+rank*17:
            x,y = (644,265) if not rank else (493,241)
            mist(c,x,y,210,190,0xffe2b3,202)
            for i in range(14):
                angle = 1.3*i
                blade(c,x,y,x+95*cos(angle),y+93*sin(angle),
                      x+(n%7+4)*25*cos(angle),y+180*sin(angle),4,0xffedd4)
    if n>=636:
        u = ease(n,635,645)
        shape(c,(1320,-120,620-205*u,-80,781-312*u,157,1320,279),W,int(252*u),6)
    wash(c,33,0x2a2124,38)
    mist(c,123,77,410,300,W,65)
    mist(c,922,448,429,323,K,47)


def _last(c,n):
    grad(c,[0x383338,0x9e9996,0xe0d9d5,0x746e6f])
    wash(c,25,W,155,-210+1.8*(n-646),35,1560,571)
    if n<666:
        u = phase(n,646,665)
        v = ease(n,654,665)
        at(c,737-200*v,118,2.64-1.25*u,-9+11*u)
        shape(c,(0,46,286,21,405,-76,421,-55,348,69,316,172,-114,280),0xe5e0e0,255,4)
        _fighter(c,0,0,1,-1,True,8)
        _sabre(c,-67,76,1,81+174*v)
        _arm(c,19,81,-32,150,-178,135-170*v,.84,SCALE)
        c.restore()
        blade(c,55,489,316,221,1279,-19+320*v,17,W,210)
        spray(c,12,414,208,343,166,311,4,W,171)
        return
    u = ease(n,709,722)
    wide = ease(n,718,798)
    t = (n-666)/8
    at(c,623,319,1.31-.74*wide)
    for sign in (-1,1):
        for j in range(8):
            x = sign*(299+j*172)
            at(c,x,106,.6+sin(j*9)*.14,67+41*j)
            _rider(c,0,0,1,0,-sign)
            c.restore()
    wash(c,73,0xddd6d2,113,-1420,-842,2840,1527)
    mist(c,3,69,1058,328,0xe4dfdd,231)
    line(c,[(-384,203),(-338,-87)],10)
    line(c,[(-382,-12),(-315,-1)],10)
    line(c,[(-350,2),(-336,-115)],15)
    blade(c,-376,240,-353,110,-338,-48,13,0x352f34)
    spray(c,33,-352,5,17,91,116,6)
    # Reverse angle: fallen shoulder, raised palm, foreshortened boots.
    at(c,-142+45*u,55-42*u,.81,-23+16*u)
    shape(c,(-35,-10,-53,66,13,84,76,76,194,223,305,101,240,65,
             190,35,75,12,70,-16),0x9c9596,240,4)
    _arm(c,13,24,51,41,79,-50,.71,0xa09a97)
    for j in range(5):
        blade(c,78,-51,70+j*5,-77,61+j*10,-89+2*j,6,W)
    shape(c,(-38,-23,-62,-59,4,-56,0,-86,5,-46,58,-52,39,0,
             27,32,-33,29,-38,-23),0x9e9596,255,4)
    blade(c,-20,-40,-8,-24,-16,21,5)
    c.restore()
    for k in range(2):
        at(c,-61+35*k,94+39*k,.78,-39+24*k)
        shape(c,(0,12,43,-13,85,-8,122,-11,156,-3,197,28,215,38,
                 209,49,222,65,220,81,130,49,110,52,27,58),REDMAIL,255,4)
        orb(c,4,22,25,57,0x858084)
        for i in range(7):
            line(c,[(-12,-9+9*i),(17,-16+9*i)],1)
        c.restore()
    x,y = 71-u*85,-113+u*104
    wave = 41*sin(t)
    shape(c,(x,y+50,173,26,240,35+wave,314,-70+wave,
             263,38+wave,220,-82+wave,x,y+8),0xddd9d5,255,4)
    _fighter(c,x,y,.66,-1,True,-23)
    b = (1-u)*-211-16
    _sabre(c,x-61,b,.86,-139+u*205)
    _arm(c,x+40,y+62,x+64,b+38,x-64,b,.8,SCALE)
    _arm(c,x-19,y+64,x-32,b+42,x-53,b+13,.76,0xaaa9aa)
    if n>=755:
        shape(c,(x,y+21,50,-89,49+wave,-123,182,-261,
                 100,-206,51+wave,-100,x,y-4),K,int(145*phase(n,755,775)))
    c.restore()
    mist(c,508,468,730,206,W,122-76*u)
    spray(c,40,600,261,456,163,100,2,W,135)


def combat(c,n):
    if n<559:
        _stampede(c,n)
    elif n<646:
        _meeting(c,n)
    else:
        _last(c,n)
