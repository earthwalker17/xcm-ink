"""U07 and U10. The same neighbours give food, whisper and celebrate."""
from functools import lru_cache
from math import sin, cos
from random import Random

from xcm.engine import canvas
from xcm.engine.brush import (INK, MILK, box, dot, draw as pen, glow, key,
                              line, place, twig, wash, ease)
from xcm.v2.characters.donors import donors
from xcm.v2.characters.figure import waking, courtyard, procession
from xcm.v2.characters.bearer import bearer
from xcm.v2.characters.sweets import children, child as _child

PINK, RED = 0xE5677A, 0xC82D2B
STONE, CHAR = 0xAEA7A8, 0x423E44


def _peach(c,x,y,s,seed):
    r=Random(seed)
    with place(c,x,y,s):
        twig(c,[(0,14),(-12,-58),(32,-118),(24,-168)],14,CHAR,32)
        for j in range(9):
            xx,yy=r.uniform(-103,123),r.uniform(-165,-71)
            twig(c,[(6,-76),(xx*.54,yy+22),(xx,yy)],4,CHAR,j)
            glow(c,xx,yy,62,PINK,85)
            for _ in range(16):
                dot(c,xx+r.gauss(0,22),yy+r.gauss(0,14),r.uniform(3,13),6,PINK,r.randrange(36,131))


def _wall(c,r):
    for _ in range(250):
        x,y=r.uniform(-15,1350),r.uniform(150,600)
        a=r.uniform(3,44)
        dot(c,x,y,22,15,0x655E61,a)
        line(c,x-11,y-12,x+7,y-11,3,MILK,2*a)
    for _ in range(210):
        x,y=r.uniform(0,1470),r.uniform(-80,560)
        line(c,x,y,x+r.random()*2,y+r.uniform(1,126),r.uniform(.5,4),r.choice((MILK,INK)),r.uniform(6,28))


def _room(c,r):
    box(c,0,0,1440,640,wash((0,0),(1361,36),0xD8D1CE,0xEEE9E9,0xBBB3B2))
    _wall(c,r)
    box(c,336,-15,224,300,CHAR,64)
    box(c,347,0,193,267,wash((411,12),(453,285),0xFFFAE8,MILK))
    glow(c,433,169,267,MILK,170)
    for j in range(10):
        twig(c,[(333,10*j+9),(445,10*j+6),(567,10*j+3)],14,CHAR,j,178)
    for x in (368,508):
        line(c,x,0,x,187,1.7,CHAR)
        dot(c,x,186,3,7,CHAR)
    for i in range(2):
        x,y=108+66*i,134+115*i
        with place(c,x,y,1-.36*i,-31):
            dot(c,0,0,98,66,wash((-64,0),(95,5),0x938888,0xBFB1A7))
            dot(c,0,0,98,66,CHAR,137,3)
            for j in range(18):
                pen(c,f"-74 5/{j*6-65} {r.uniform(-110,120)} 71 -7",None,1.3,r.uniform(13,160),INK)
            pen(c,"-58 4/-7 -61 62 -6/8 -33 -58 4",CHAR,a=135)
    line(c,52,106,69,0,4,CHAR)
    line(c,169,80,69,0,4,CHAR)
    box(c,1012,0,57,540,CHAR,154)
    for x,y,s in ((-255,397,.9),(435,393,1.3)):
        with place(c,x,y,s):
            for side in (21,368):
                twig(c,[(side,43),(side+3,262),(side-8,319)],29,CHAR,19)
            pen(c,"0 20/378 0/426 28/41 58/0 20",0x958882,2)
            pen(c,"40 57/426 28/426 51/40 85",CHAR,a=165)
            for i in range(26):
                xx=r.uniform(47,260)
                line(c,xx,47-xx*.057,xx+83,40-xx*.057,2,INK,r.uniform(12,61))
            for i in range(3):
                dot(c,154+i*28,11-i*4,21,16,wash((154,3),(159,22),0xA09A90,0x362D30))
                line(c,154+i*28,1-i*4,146+i*28,-17,2)
    pen(c,"2 393/-18 371 -5 345 6 338/19 320/17 305/47 304/47 337/71 384 51 396/2 393",MILK,4)
    pen(c,"1100 540/1104 474 1193 461 1382 514/1440 640/1000 638",MILK,4,168)


def _courtyard(c,r):
    box(c,0,0,1440,640,wash((23,0),(861,52),0xEEE8E8,0xFFFEFC,0xEEE9E9,MILK))
    for j in range(230):
        x,y=r.uniform(-10,1440),r.uniform(180,600)
        a=r.uniform(12,39)
        twig(c,[(x,y),(x+r.uniform(21,64),y+r.uniform(-7,4))],
             r.uniform(5,36),STONE,j,a,1)
    box(c,199,139,166,424,wash((320,130),(211,574),0x6C6162,0x716466,0x948887),225)
    for i in range(24):
        x=r.uniform(197,363)
        line(c,x,165,x+2,567,r.uniform(.6,6),CHAR,r.uniform(6,30))
    for j in range(11):
        y=145+j*16
        twig(c,[(209,y),(288,y+3),(361,y-5)],7,MILK,j,r.randint(67,146))
    for x in (190,371):
        twig(c,[(x,133),(x,287),(x+5,575)],21,0x726969,x,137)
        glow(c,x,510,78,RED,126)
    box(c,757,197,118,132,STONE,54)
    for j in range(3):
        box(c,764+36*j,199,24,78,MILK,206)
    for x in range(-50,660,4):
        width=r.uniform(7,27)
        twig(c,[(x-64,0),(x,89),(x+16,r.uniform(156,205))],width,0x706769,x,51,5)
    glow(c,542,146,127,MILK,159)
    for j in range(12):
        for side in (1,-1):
            twig(c,[(480,193+j*14),(480+side*20,219+j*14)],11,RED,j,91,2)
    for j in range(30):
        x=r.randint(0,1320)
        twig(c,[(x,570),(x+r.randint(-24,18),519),(x+47,485)],63,STONE,j,76,5)
    for x in (22,101):
        twig(c,[(x,373),(x-16,510),(x-23,636)],21,CHAR,40)
    twig(c,[(-10,378),(28,381),(138,379)],20,CHAR,52)
    for y in (490,508):
        twig(c,[(-10,y),(28,y),(128,y-3)],27,CHAR,y,155)
    twig(c,[(1039,634),(1180,528),(1240,407),(1300,209),(1220,80),(938,-91)],82,CHAR,43)
    pen(c,"1069 625/1241 425 1303 254/1258 453 1135 607",CHAR,a=152)
    twig(c,[(1305,208),(1200,132),(1032,78),(893,-37)],34,CHAR,45)
    twig(c,[(1164,163),(1109,109),(987,115),(930,58)],20,CHAR,33)
    for i in range(17):
        x=r.randint(736,1340)
        y=46+int((x-879)*.19)+r.randint(-76,47)
        twig(c,[(x+111,y+32),(x+11,y),(x-69,y-47)],r.uniform(4,17),CHAR,80+i)
        glow(c,x,y,49,PINK,83)
        for _ in range(7):
            a=x+r.gauss(0,47)
            b=y+r.gauss(0,23)
            dot(c,a,b,r.uniform(4,13),r.uniform(6,14),PINK,r.randint(65,190))
            glow(c,a-3,b,21,PINK,83)


def _street(c,r):
    box(c,0,0,1440,640,wash((0,-36),(0,485),0xF4F0F1,MILK,MILK))
    for side in (1,-1):
        with place(c,704,451,1,0,side<0):
            for j in range(6):
                x=r.uniform(123,460)
                y=r.uniform(-204,-80)
                twig(c,[(x-54,y+92),(x,y),(x+65,y-21)],8,CHAR,j,79)
                for i in range(33):
                    glow(c,r.gauss(x,44),r.gauss(y,23),r.uniform(17,56),
                         0x766971 if i%7 else PINK,r.uniform(22,54))
            for j in range(3):
                x=187+j*136
                z=(.31,.69,1.55)[j]*(1 if side<0 else .68)
                with place(c,x,0,z):
                    pen(c,"-94 177/-94 -52/7 -147/214 -270/220 175",
                        wash((0,-174),(22,164),0xE4DAD0,0xF5EDE8,MILK),1,238,STONE)
                    pen(c,"-115 -48/5 -166/201 -303/246 -264/-5 -118/-115 -48",
                        wash((74,-180),(86,-157),0x877E7B,0xD7CCC6),a=173)
                    for i in range(61):
                        h=r.uniform(-76,108)
                        line(c,h-19,-109-h*.79,h+11,-73-h*.79,2,CHAR,r.uniform(12,66))
                    for dx in (22,52,82,112,142):
                        line(c,dx,-99-dx*.7,dx,27-dx*.51,6,CHAR,101)
                    line(c,16,-52,147,-142,3,CHAR,119)
                    for k in range(3):
                        with place(c,2,-100+41*k,1,-14+r.uniform(-8,8)):
                            dot(c,0,0,19,18,RED,133)
                            for i in range(5):
                                line(c,-11+i*5,8,-19+i*5,15,1.4,MILK,94)
                    for i in range(6):
                        twig(c,[(-25+i*4,146),(-34+i*4,36),(-34+i*4,-65)],
                             8,STONE,i,131,3)
            for j in range(4):
                x=r.uniform(461,678)
                y=r.uniform(-420,-323)
                twig(c,[(738,-493),(x,y),(x-111,y+36)],7,CHAR,33+j,152)
                for k in range(8):
                    a=x-16*k
                    b=y+4*k
                    twig(c,[(a,b),(a-32,b+r.uniform(-31,59))],r.uniform(5,14),
                         CHAR,k+j,179 if side<0 else 89,3)
    glow(c,633,409,299,MILK,218)


def _valley(c,r):
    box(c,0,0,1440,640,wash((0,0),(0,585),0xFBF4ED,MILK,0xFDFDFD))
    for i in range(18):
        x=r.uniform(-64,1410)
        height=165+abs(x-639)*.29+r.uniform(-97,22)
        for j in range(15):
            dx=r.uniform(67,208)
            h=height*r.uniform(.83,1.05)
            pen(c,f"{x-dx} 372/{x-11} {455-h-59} {x} {455-h}/{x+58} {443-h} {x+dx} 389",
                wash((x,431-h),(x,413),0x665E63,MILK),a=r.uniform(6,23))
    for i in range(24):
        x,y=r.uniform(0,1389),r.uniform(421,594)
        s=r.uniform(.22,.48)
        twig(c,[(x-160,y+8),(x,y),(x+282,y+3)],16,STONE,i,151)
        _peach(c,x+104,y,s,i)
        with place(c,x,y,s):
            box(c,-55,-36,110,39,MILK)
            pen(c,"-94 -33/-4 -68/84 -29/0 -22",CHAR)
            box(c,-26,-21,11,16,STONE)
            box(c,27,-21,17,21,STONE)
    box(c,0,0,1440,640,MILK,74)


@lru_cache(maxsize=2)
def _backdrop(which):
    surface=canvas.Surface(2880,1280)
    brush=surface.getCanvas()
    brush.scale(2,2)
    (_room,_courtyard,_street,_valley)[which](brush,Random(498+which))
    return surface.makeImageSnapshot()


def _scene(c,which,x,y,s):
    c.drawImageRect(_backdrop(which),canvas.Rect.MakeXYWH(x,y,1440*s,640*s))


def _plum_tree(c,n):
    s=key(n,(1719,1.045),(1822,.932))
    _scene(c,1,min(0,640-641*s),-8,s)
    glow(c,640,340,337,MILK,83)
    glow(c,424 if n<1788 else 278,422,161,MILK,133)
    courtyard(c,n)
    children(c,n,_child)
    for i in range(22):
        dx=(n-1719)*1.7
        dot(c,723+571*sin(i*3.7)-dx,(i*91+dx*(1+i%3))%605,4,2,PINK,117)


def _market(c,n):
    _scene(c,2,-69+29*cos(n/15),-15,1.02)
    procession(c,n)
    bearer(c,n)


def _line(c,n):
    _scene(c,3,-69+29*cos(n/15),-15,1.02)
    procession(c,n)
    donors(c,n)
    if n>=2006:
        box(c,0,0,1280,540,MILK,185*ease((n-2006)/4))


def _dissolve(c,draw,n,start,end):
    # Merge the silhouettes with their own scenery on the two short overlaps.
    factor=c.image.width()/1280
    incoming=canvas.Surface(c.image.width(),c.image.height())
    layer=incoming.getCanvas()
    layer.scale(factor,factor)
    draw(layer,n)
    c.drawImageRect(incoming.makeImageSnapshot(),canvas.Rect.MakeWH(1280,540),
                    ink=canvas.Paint(Alphaf=ease((n-start)/(end-start))))


def _gifts(c,n):
    if n<1719:
        pan=key(n,(1598,0),(1654,39),(1719,7))
        s=key(n,(1598,1.08),(1656,1.04),(1718,.76))
        _scene(c,0,640-620*s+pan,257-266*s,s)
        waking(c,n)
        if n>=1664:
            u=ease((n-1664)/54)
            with place(c,640,281,2.42-u*1.67):
                for j in range(-6,7):
                    twig(c,[(153*j,-427),(154*j,-11),(153*j,430)],28,CHAR,j,207*ease((n-1664)/18),4)
                for j in (-1,1):
                    twig(c,[(-940,j*192),(-135,j*195),(1083,j*184)],37,CHAR,j,218*ease((n-1673)/12))
        if n>=1710:
            box(c,0,0,1280,540,MILK,231*ease((n-1710)/9))
        return
    if n<1822:
        _plum_tree(c,n)
        if n>1813:
            _dissolve(c,_market,n,1813,1822)
    elif n<1889:
        _market(c,n)
        if n>1880:
            _dissolve(c,_line,n,1880,1889)
    else:
        _line(c,n)


def draw(c,n):
    if n<2010:
        _gifts(c,n)
    else:
        from xcm.v2.characters.reunion import reunion
        reunion(c,n)
