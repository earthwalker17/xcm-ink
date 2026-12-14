"""The white stroke rolls into a river of lotus flowers. The first two
blinks use the travel of the eyelid itself as a cut to a nearer distance.
"""
from math import cos, sin, pi
from random import Random
from functools import lru_cache

import cv2 as cv
import numpy as np

from xcm.engine import canvas as sk
from xcm.engine.brush import key
from ..characters.pond import farmer, child, stride

from .reed import (K, W, at, blade, ease, fill, grad, line, loaded, mist,
                   orb, phase, shape, sheet, spray, wash, wet)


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


@lru_cache(3)
def _leaves(depth):
    """Two levels of focus behind the hand and a soft foreground lip."""
    layer=sk.Surface(1280,540)
    c=layer.getCanvas()
    if depth<2:
        grad(c,[0xf8f6ef,W,W])
        for x,y,s in ((96,538,2.74),(246,384,2.19),(44,-16,2.31),(1390,143,2.34)):
            _leaf(c,x,y,s,x%55,31+x)
        blade(c,363,540,421,261,392,240,5)
        _flower(c,392,253,2.02,14,True)
        blade(c,1220,412,1223,313,1104,230,3)
        _flower(c,1104,228,.89,-34,True)
        mist(c,307,287,576,375,W,91)
        spray(c,36,405,438,340,72,188,3)
    else:
        _leaf(c,1163,486,2.84,44,104)
        _leaf(c,923,617,2.3,-22,105)
    image=layer.makeImageSnapshot()
    pixels=np.frombuffer(image.bits(),np.uint8).reshape(540,1280,4)
    cv.GaussianBlur(pixels,(0,0),(1.25,4.2,2.7)[depth],dst=pixels)
    return image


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
        child(c,766+29*u+2*stride(n,True),359+10*u-3*stride(n,True)**2,.22+.21*u,n)
        farmer(c,836+54*u+3*stride(n),311+7*u-4*stride(n)**2,.14+.107*u,n)
        mist(c,583,330,1306,604,W,116*(1-u))
    elif n<1574:
        c.drawImage(_leaves(0),0,0)
        focus=ease(n,1545,1562)
        if focus:
            c.drawImage(_leaves(1),0,0,ink=wet(K,255*focus))
        farmer(c,782-13*phase(n,1531,1570),153,1,n,True)
        c.drawImage(_leaves(2),0,0)
    _blink(c,n)
