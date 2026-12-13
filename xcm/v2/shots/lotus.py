"""The white stroke rolls into a river of lotus flowers. The first two
blinks use the travel of the eyelid itself as a cut to a nearer distance.
"""
from math import cos, sin, pi
from random import Random
from functools import lru_cache

from xcm.engine import canvas as sk
from xcm.engine.brush import key

from .reed import (K, W, at, blade, ease, fill, grad, line, loaded, mist,
                   orb, phase, shape, sheet, spray, wash)


def _river(c,n):
    grad(c,[0xd1cdcd,0xe1dddc])
    wash(c,13,W,67)
    if n < 1353:
        # Carry a dry nib into three progressively wider bends. Pressure is
        # vertical across the field so the fibres cannot fold at a tight turn.
        y = key(n,(1281,613),(1290,419),(1297,332),(1305,245),(1317,209),
                (1325,144),(1332,111),(1337,29),(1343,-418))
        x = 640+53*ease(n,1299,1314)
        w = 19-16*ease(n,1281,1304)
        if n<1325:
            opacity=255*(1-ease(n,1310,1325))
            loaded(c,[(x-7*sin(i*.061),-70+(y+70)*i/38,w) for i in range(39)],
                   W,opacity,26,11)
        if n<1296:
            orb(c,640,291+11*(n-1280),8,13,K,130)
        spread=1+.41*ease(n,1317,1336)
        vanish=ease(n,1324,1332)
        curves = [
            ((0,0),(0,28),(289,11),(289,55),w,15,1288,1303),
            ((289-399*vanish,55-50*vanish),(289-529*vanish,91-71*vanish),
             (-314,80),(-314,146-41*vanish),15-14*vanish,32,1303,1320),
            ((-314,146-41*vanish),(-314,216-41*vanish),(289,170-32*vanish),
             (289,262-28*vanish),32,55,1320,1328),
            ((289,262-28*vanish),(289,345),(-510,398),(-640,686),55,178,1328,1334)]
        for j,(start,b,d,tip,r0,r1,on,off) in enumerate(curves):
            length=phase(n,on,off)
            if length==0:
                break
            if j==0 and vanish==1:
                continue
            rng=Random(191+j)
            curve=[]
            for i in range(101):
                t=length*i/100
                q=1-t
                a,h=(start[k]*q**3+3*b[k]*t*q*q+3*d[k]*t*t*q+tip[k]*t**3
                     for k in (0,1))
                pressure=(r0*q+r1*t)*(1+.04*sin(24*t)+.03*sin(73*t))
                u=x+spread*a
                v=y+h*(1+.25*ease(n,1331,1337))
                curve.append((u,v,pressure))
            fade=255*(1-ease(n,1324,1327)) if j==0 else 255
            def fibre(offset):
                return [(a,h+radius*(offset+rng.uniform(-.034,.034))) for a,h,radius in curve]
            fill(c,fibre(1)+fibre(-1)[::-1],W,fade)
            orb(c,u,v,pressure*.64,pressure,W,fade)
            for i in range(21):
                start=rng.randrange(32)
                offset=rng.uniform(-1.13,1.13)
                line(c,fibre(offset)[start:rng.randint(70,101)],rng.uniform(.5,3),
                     W if abs(offset)>.75 else 0xbdb3c1,fade*(.52 if abs(offset)>.75 else .05))
            spray(c,82+j,u,v,pressure*.88,pressure*.81,126,3,W,fade*.61)
        sheet(c,W,255*ease(n,1335,1346))
    else:
        sheet(c,W)
    if n<1342:
        return
    speed = phase(n,1344,1408)
    rng=Random(32)
    for i in range(45):
        x = rng.uniform(-700,1960)
        length = ((i*.21-speed*1.73)%1.0)*.73+.45
        a = 651+(x-651)*length
        y = -157+length*1039
        blade(c,605-.37*(1-speed)*(x-635),-93,676+(a-582)*.25-410*(1-speed),245,
              a,y,24,0xe2dfdf,rng.randint(14,69))
    for side in (-1,1):
        path = []
        for i in range(42):
            u = i/41
            path.append((640+side*508*u,23+637*u,8+18*u))
        loaded(c,path,0xccc5c4,16,62+side,25)
    if n>1401:
        u=phase(n,1401,1479)
        s=1.54-.69*u
        c.drawImageRect(_margin(),sk.Rect.MakeXYWH(638-742*s,-931+898*u,1484*s,675*s),
                        None)
        mist(c,640,-72,651,291,W,172)


def _flower(c,x,y,s,turn,pink):
    at(c,x,y,s,turn)
    for i in range(7):
        at(c,0,0,.69+.21*sin(i*13),i*28-88)
        shape(c,(0,0,-27,-11,-13,-37,0,-47,17,-32,28,-17,0,0),
              W,255,1.3)
        blade(c,0,-2,2,-26,0,-47,16,0xbc465b,147 if pink else 46)
        blade(c,-3,-15,-4,-33,-2,-42,5,0xd52335,123 if pink else 11)
        blade(c,2,-3,9,-17,2,-31,3,K,118)
        c.restore()
    c.restore()


def _leaf(c,x,y,s,angle,seed):
    rng=Random(seed)
    at(c,x,y,s,angle)
    strength = rng.randint(103,199)
    for i in range(9):
        length=rng.uniform(.67,1.16)
        at(c,0,0,length,-119+i*33)
        shape(c,(0,0,-17,-13,-31,-57,-21,-70,-9,-83,-1,-70,3,-74,
                 23,-86,39,-32,0,0),K,strength)
        blade(c,-4,0,-15,-33,-8,-71,21,K,rng.randint(25,103))
        blade(c,-4,0,-13,-29,-2,-67,3,W,90)
        c.restore()
    for i in range(6):
        a=-1.3+i*.83
        blade(c,0,0,38*cos(a),43*sin(a),70*cos(a-.15),62*sin(a-.23),2,K,177)
    spray(c,seed,3,-4,43,24,86,4,W,195)
    spray(c,seed,17,12,76,49,77,3,K,143)
    c.restore()


@lru_cache(1)
def _margin():
    surface = sk.Surface(2226,1013)
    c = surface.getCanvas()
    c.scale(1.5,1.5)
    rng = Random(82)
    for i in range(96):
        u=i/96
        side = rng.choice((-1,1))
        y=87+u*536
        x=742+side*rng.uniform(64+225*u,816)
        s = (.18+u*.97)*rng.uniform(.51,1.16)
        blade(c,x+17*s,y+113*s,x+19*s,y-88*s,x,y-32*s,3*s,K,133)
        if i%7:
            _leaf(c,x,y,s,rng.uniform(-65,65),i)
        else:
            _flower(c,x,y-33*s,s,side*11,i%2)
    for x,y in ((462,432),(1118,319),(894,203),(288,636)):
        blade(c,x,y,x+12,y-132,x-47,y-157,3,K,248)
        _flower(c,x-47,y-157,1.38,17,True)
    return surface.makeImageSnapshot()


@lru_cache(1)
def _hills():
    surface = sk.Surface(2064,912)
    c=surface.getCanvas()
    c.scale(1.5,1.5)
    grad(c,[0xf8f4ef,0xfffcfb,W])
    rng=Random(867)
    for j,(x,y,r) in enumerate(((383,161,86),(712,11,146),(901,89,159),
                                 (1207,-66,161),(236,31,102),(54,-16,143),(885,132,114))):
        path=[(x-1.8*r,434)]
        for i in range(81):
            u=(i-40)/31
            q=y+340*min(1,1-cos(u*1.14))**.7+17*sin(u*9)+7*cos(u*21+j)+rng.uniform(-5,5)
            path.append((x+1.34*r*u,q))
        path.append((x+r*1.8,434))
        fill(c,path,0x675f60,38+j*6)
        for i in range(46):
            a,b=path[rng.randint(1,78)]
            blade(c,a,b,a+rng.uniform(-67,28),b+82,a+rng.uniform(-70,70),345,
                  rng.uniform(5,48),K,rng.randint(3,32))
        spray(c,j,x+4,y+78,r,61,64,6,K,35)
    mist(c,632,302,1485,234,W,234)
    mist(c,710,365,1731,179,W,250)
    for j in range(19):
        x = rng.uniform(-138,1417)
        y = rng.uniform(324,411)
        blade(c,x-87,y,x+12,y-41,x+169,y,19,K,34)
        spray(c,71+j,x,y-4,54,11,74,4,K,100)
    for i in range(80):
        x,y=rng.uniform(0,1358),rng.uniform(363,612)
        s=rng.uniform(.18,.47)
        if 687<x<1005 and 364<y<505:
            continue
        _leaf(c,x,y,s,i*17,18+i)
    for x,y,s in ((164,337,.89),(186,583,1.4),(573,398,.82),(1264,518,1.53),
                   (1227,421,.84),(441,505,1.3),(721,604,1.66),(10,483,.96)):
        blade(c,x+14,631,x-37,y-60,x,y,3*s,K,181)
        _flower(c,x,y,s,x%35-18,x%2==0)
        _leaf(c,x+56,y+151,s,x%78,78+x)
    wash(c,72,W,58)
    return surface.makeImageSnapshot()


def _farmer(c,x,y,s,n,greet=False):
    at(c,x,y,s,0)
    breath=sin(.22*n)
    # Sleeves, sandals and an overlapping linen robe.
    for side in (-1,1):
        off = 21*side*sin(.61*n)
        line(c,[(side*31,188),(side*57,278),(side*60+off,325)],38,0x6a6264)
        orb(c,side*57+off-8,326,31,16)
    shape(c,(-36,21,-145,46,-98,173,-126,231,-58,202,78,257,100,215,
             87,148,36,16,29,17),0xded9d8,255,4)
    shape(c,(-40,18,-11,49,36,67,36,123,31,91,-35,73,-40,18),0xaaa4a7,255,2)
    shape(c,(51,30,109,44,84,61,131,92,148,84,151,114,134,128,
             97,135,85,78,62,92),0xc8c4c4,255,3)
    blade(c,114,93,135,89,124,76,5)
    blade(c,-53,34,11,76,43,135,6,K,159)
    blade(c,-56,39,-23,109,30,123,28,K,60)
    line(c,[(-91,135),(-11,142),(76,135)],21,0x393639)
    blade(c,-95,133,-27,121,75,131,7)
    for i in range(5):
        blade(c,-91+i*24,195,-83+i*24,172,-67+i*25,146,6,K,77)
    at(c,-6,-14+breath,1,-7)
    shape(c,(-99,-9,-105,-68,-58,-96,7,-89,52,-82,124,-10,89,4,
             49,22,-99,13,-99,-9),0xb5b0b2,255,3)
    for j in range(12):
        blade(c,-102+j*10,-24,-83+j*10,-23,-62+j*10,3,1.8,K,113)
    blade(c,-72,-68,-27,-96,58,-63,9,W,160)
    blade(c,-86,-23,-57,-80,78,-35,14,K,60)
    for j in range(7):
        blade(c,-84+j*19,-26,-55+j*17,-33,-28+j*13,-82,1.5,K,109)
    orb(c,0,0,44,41,W)
    shape(c,(-42,10,-44,-66,52,-63,39,3,38,-29,-29,-52,-42,10))
    for d in (-1,1):
        x=d*16
        blade(c,x-9,0,x-1,-8,x+10,0,4)
        blade(c,x-10,-7,x-3,-17,x+11,-7,5)
        blade(c,x-9,9,x+4,17,x+12,6,1.5)
        blade(c,-2,14,24*d,9,29*d,35,11)
        orb(c,d*43,5,5,12,0xb8b1b2)
    orb(c,-2,24,13,9)
    blade(c,-10,25,2,33,11,24,4,0xe4897f)
    for j in range(6):
        blade(c,-14+j*4,32,3+j*3,39,4+j*3,79-6*j,8)
    line(c,[(-7,7),(-4,11),(3,10)],1.6)
    c.restore()
    at(c,-58,57,1,4*breath if greet else 18*breath)
    shape(c,(4,-18,-36,-43,-57,-25,-71,11,-76,40,-18,56,1,8),0xcec9c8,255,4)
    orb(c,-53,1,36,21)
    at(c,-60,-16,1,-33+3*breath)
    for j in range(5):
        angle=(j-2)*.57
        a,b=31*sin(angle),-42*cos(angle)
        line(c,[(a*.38,b*.39),(a,b)],11)
        line(c,[(a*.38,b*.39),(a,b)],7,0xdbd2d0)
    orb(c,0,0,19,22,0xdbd2d0)
    blade(c,-16,-4,6,-13,10,7,2.5)
    c.restore()
    c.restore()
    c.restore()


def _child(c,x,y,s,n):
    at(c,x,y,s)
    for j in (-1,1):
        orb(c,j*29,-28,12,13)
        line(c,[(j*12,60),(j*27,94+11*sin(n*.68)*j)],15)
        line(c,[(j*16,31),(j*49,44+10*sin(n*.42))],14,0x958f8f)
    shape(c,(-23,21,-22,26,-21,39,-38,64,-4,69,21,73,41,62,
             32,45,24,33,21,19),0xa18f91,255,3)
    orb(c,0,0,35,30,K)
    orb(c,0,3,34,24,W)
    for j in (-1,1):
        orb(c,j*12,4,3,5)
    orb(c,0,14,7,4)
    blade(c,-32,-18,1,-10,38,-7,14)
    c.restore()


def _blink(c,n):
    if n>=1574:
        sheet(c,K)
        return
    if n<1486 or 1522<=n<1538 or n>=1567:
        p = min(abs(n-v) for v in (1478,1529,1573))*.15
        for side in (-1,1):
            at(c,640,283,1,0,side)
            h=422*p*p+25
            for j in range(4):
                path=( -850,-h*.39,-254,-1.41*h-j*14,210,-1.24*h-j*14,850,-h*.49,
                      854,-681,-881,-679,-850,-h*.39)
                shape(c,path,0x040207,147)
            c.restore()
        sheet(c,0x030105,207*(1-p)**2 if p<1 else 0)


def draw(c,n):
    if n<1478:
        _river(c,n)
        return
    if n<1531:
        u=phase(n,1478,1529)
        s=1+.071*u
        c.drawImageRect(_hills(),sk.Rect.MakeXYWH(-69*u,-18*u,1376*s,608*s),
                        None)
        _child(c,789+14*u,370+68*u+5*sin(n*.58),.22+u*.56,n)
        _farmer(c,845+77*u,349-7*u+4*sin(n*.56),.13+u*.36,n)
        mist(c,583,330,1306,604,W,116*(1-u))
    elif n<1574:
        grad(c,[0xf8f6ef,W,W])
        for x,y,s in ((96,538,2.74),(360,409,1.87),(44,94,2.31),(1200,444,2.39),(1390,143,2.34)):
            _leaf(c,x,y,s,x%55,31+x)
        blade(c,379,537,421,261,421,221,4)
        _flower(c,421,221,1.71,14,True)
        mist(c,307,287,576,375,W,95)
        _farmer(c,771+41*phase(n,1531,1570),178,1.41,n,True)
        _leaf(c,1102,608,1.86,44,104)
        spray(c,36,405,438,340,72,188,3)
    _blink(c,n)
