"""U07 and U10. The same neighbours give food, whisper and celebrate."""
from functools import lru_cache
from math import sin, cos, radians
from random import Random

from xcm.engine import canvas
from xcm.engine.brush import (INK, MILK, bloom, box, dot, draw as pen, glow, key,
                              line, place, twig, wash, ease)
from xcm.v2.characters.nian import girl

PINK, RED = 0xE5677A, 0xC82D2B
SKIN, STONE, CHAR = 0xFEEFE9, 0xAEA7A8, 0x423E44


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
    box(c,0,0,1440,640,0xFCF8F9)
    _wall(c,r)
    for x in (207,771):
        box(c,x,112,166,367,0x898080,46 if x>700 else 218)
        for j in range(10):
            line(c,x,132+j*16,x+167,126+j*16,6,MILK,96)
        for dx in (4,57,122,166):
            line(c,x+dx,129,x+dx,460,12,0x695F60,79)
    for j in range(310):
        x=r.uniform(-70,1021)
        twig(c,[(x,0),(x+13,88),(x+24,123+r.uniform(0,94))],r.uniform(3,18),0x706769,j,50,2)
    for j in range(14):
        for side in (1,-1):
            twig(c,[(517,177+j*14),(517+side*20,203+j*14)],11,RED,j,97,2)
    for x in (22,101):
        twig(c,[(x,395),(x-16,510),(x-23,636)],21,CHAR,40)
    twig(c,[(-10,406),(28,410),(176,401)],20,CHAR,52)
    twig(c,[(1017,654),(1166,507),(1250,397),(1311,219),(1178,104),(928,-92)],86,CHAR,43)
    twig(c,[(1314,201),(1174,102),(943,63),(670,-85)],32,CHAR,45)
    for i in range(20):
        x=r.randint(663,1340)
        y=75+int((x-879)*.23)+r.randint(-114,65)
        twig(c,[(x+111,y+32),(x+11,y),(x-80,y-71)],r.uniform(4,17),CHAR,80+i)
        glow(c,x,y,51,PINK,92)
        for _ in range(10):
            a=x+r.gauss(0,52)
            b=y+r.gauss(0,26)
            dot(c,a,b,r.uniform(4,14),r.uniform(6,13),PINK,r.randint(73,218))
            dot(c,a-2,b,2,2,MILK,115)


def _street(c,r):
    box(c,0,0,1440,640,wash((0,-36),(0,485),0xE5DAD8,MILK,MILK))
    for side in (1,-1):
        with place(c,640,441,1,0,side<0):
            for j in range(4):
                x=59+j*134
                s=.29+j*.39
                _peach(c,x,0,s,j+85)
                with place(c,x,0,s):
                    pen(c,"-6 68/0 -123/214 -275/216 172",0xEEE5DB,1,224,STONE)
                    pen(c,"-48 -80/184 -303/251 -266/-48 -80",0x786F6C,a=193)
                    for dx in range(11,151,18):
                        line(c,dx,-63-dx*.8,dx,6-dx*.77,5,CHAR,93)
                    for k in range(3):
                        dot(c,4,-84+47*k,17,19,RED,134)
                        line(c,6,-68+47*k,6,-52+47*k,2,RED,137)
            for j in range(19):
                twig(c,[(564,-412),(470,-355),(r.uniform(248,444),-371+r.gauss(0,60))],
                     r.uniform(8,22),CHAR,33+j,106)


def _valley(c,r):
    box(c,0,0,1440,640,wash((0,0),(0,585),0xFBF4ED,MILK,0xFDFDFD))
    for i in range(18):
        x=r.uniform(-64,1410)
        height=178+abs(x-639)*.45+r.uniform(-120,65)
        for j in range(15):
            dx=r.uniform(67,208)
            h=height*r.uniform(.83,1.05)
            pen(c,f"{x-dx} 372/{x-11} {455-h-59} {x} {455-h}/{x+58} {443-h} {x+dx} 389",
                wash((x,431-h),(x,413),0x665E63,MILK),a=r.uniform(6,23))
    for i in range(24):
        x,y=r.uniform(0,1389),r.uniform(375,578)
        s=r.uniform(.26,.69)
        twig(c,[(x-160,y+8),(x,y),(x+282,y+3)],16,STONE,i,151)
        _peach(c,x+104,y,s,i)
        with place(c,x,y,s):
            box(c,-55,-36,110,39,MILK)
            pen(c,"-94 -33/-4 -68/84 -29/0 -22",CHAR)
            box(c,-26,-21,11,16,STONE)
            box(c,27,-21,17,21,STONE)


@lru_cache(maxsize=2)
def _backdrop(which):
    surface=canvas.Surface(2880,1280)
    brush=surface.getCanvas()
    brush.scale(2,2)
    (_room,_courtyard,_street,_valley)[which](brush,Random(498+which))
    return surface.makeImageSnapshot()


def _scene(c,which,x,y,s):
    c.drawImageRect(_backdrop(which),canvas.Rect.MakeXYWH(x,y,1440*s,640*s))


def _sweets(c,x,y,s,angle):
    with place(c,x,y,s,angle):
        line(c,0,-186,0,37,4,0x886450)
        for j in range(6):
            yy=-33-j*26
            dot(c,0,yy,13,15,wash((-11,0),(12,0),0xA73436,0xEF6A68,0xB2272D))
            dot(c,-5,yy-5,3,4,MILK,207)


def _child(c,x,y,s,n,pose,bun=False):
    run=pose=='run'
    with place(c,x,y,s,(-13 if run else -4)+5*sin(n*.27),run):
        back=pose=="give"
        for side in (-1,1):
            with place(c,12*side,144,1,side*sin(n*.5)*39 if run else side*14):
                pen(c,"-32 0/22 0/30 66/-24 71/-32 0",CHAR,3)
                dot(c,3,76,33,12)
        pen(c,"-53 61/-12 30 38 49/59 110 66 159/-9 189 -70 148/-53 61",
            wash((-50,69),(74,82),0xDBCACA,0xFAF6F4,0xBDADAC),4)
        pen(c,"-64 139/0 161 63 138/66 151/3 178 -65 151",INK)
        for side in (-1,1):
            with place(c,42*side,72,1,side*(14+sin(n*.44)*20) if run else 0,side<0):
                if side==1 and not run:
                    with place(c,0,0,1,-43 if back else -8):
                        pen(c,"-9 -17/29 -7 74 -31/87 -7/38 41 -6 29",MILK,3)
                        if pose!='empty':
                            _sweets(c,84,-14,1,37 if back else -19)
                        dot(c,84,-14,11,13,SKIN)
                        dot(c,84,-14,11,13,INK,255,2)
                else:
                    pen(c,"0 -15/38 -2 63 38/36 51/-14 29 -17 11",MILK,3)
                    dot(c,55,46,11,9,SKIN)
        with place(c,1,0,1,-12 if not run else 7):
            dot(c,0,0,66,64)
            dot(c,0,2,63,61,0xFFFBFA)
            dot(c,-58,20,14,17,SKIN)
            if bun:
                dot(c,-20,-62,19,16)
                pen(c,"-60 -22/-8 -97 51 -40/30 -66 -17 -78 -60 -22")
            else:
                for j in range(-5,6):
                    h=-(61-j*j*.86)
                    pen(c,f"{j*10-6} {h}/{j*10-12} {h+10} {j*10+11} {h+32}/{j*10+3} {h+4} {j*10+11} {h}")
            if back:
                return
            for i in (-14,36):
                pen(c,f"{i-12} -9/{i} -27 {i+9} -10/{i-1} -19 {i-12} -9")
                if run:
                    pen(c,f"{i-9} 6/{i} -7 {i+10} 5",None,3)
                else:
                    dot(c,i+6,0,4,7)
                dot(c,i,16,15,5,PINK,41)
            pen(c,"10 24/25 32 43 18/40 54 10 24",0x8F454A,3)
            dot(c,33,35,5,2,0xE77779)



def _head(c,kind,feeling,turn):
    """A small vocabulary of opera brows, hair knots and painted cheeks."""
    old=kind==3
    femme=kind in (2,4,5,7)
    tone=0xE4C6B1 if old else SKIN
    if old:
        dot(c,-41,-17,27,52,CHAR)
    elif kind==5:
        dot(c,-44,-11,42,63)
        dot(c,43,-12,34,53)
    else:
        dot(c,-19,-66,21 if not femme else 31,22 if not femme else 30)
        dot(c,-25,-77,10,4,MILK,52)
        pen(c,"-2 -83/9 -75 19 -91/16 -73 1 -73",INK)
    pen(c,"-54 5/-69 -46 -30 -68 7 -67/54 -65 66 -12 57 14/"
        "65 33 42 48 14 57/-21 61 -55 32 -54 5",wash((0,-42),(20,61),tone,MILK),2.8)
    if not old:
        pen(c,"-53 5/-94 -39 -26 -91 21 -69/59 -62 63 -17 57 -8/50 -39 24 -50 11 -43/"
            "-6 -34 -21 -41 -37 -16/-52 17 -35 15 -53 5")
        if kind in (0,1):
            pen(c,"-41 19/-25 25 -17 45/6 63 38 29 53 25/41 58 1 68/-39 49 -41 19")
            pen(c,"-42 -32/4 -54 8 -23/15 -51 39 -37/23 -47 4 -53 -42 -32")
        if kind in (2,5):
            band=0xC98788 if kind==5 else STONE
            pen(c,"-58 -39/-21 -69 51 -39/56 -22/1 -50 -59 -22/-58 -39",band,2)
            for side in (-1,1):
                with place(c,13,-55,1,14,side<0):
                    pen(c,"0 0/47 -36 39 -4/36 23 0 9/0 0",band,2)
            dot(c,13,-54,10,9,band)
        if kind==4:
            for j in range(8):
                twig(c,[(8*j-32,-54),(6*j-18,-46),(8*j-24,-20)],7,INK,j)
    else:
        pen(c,"-55 13/-74 -15 -36 -43/-49 1 -40 8",CHAR)
        pen(c,"-14 37/19 55 44 29/33 50 -16 39",INK,a=127)
    dot(c,-49,9,12,13,tone)
    pen(c,"-38 12/-55 -13 -57 10/-62 16 -43 20",None,2)
    if kind==5:
        dot(c,-48,23,4,6,RED)
    for side in (-1,1):
        with place(c,10+turn*7+side*21,-4,1,0,side<0):
            if feeling in ('joy','whisper'):
                pen(c,"-15 8/-3 -10 13 5/-3 -4 -15 11")
            elif feeling=='doubt':
                pen(c,"-11 4/-1 -1 18 1/11 12 -11 4",MILK,1.3)
                dot(c,2+side*turn*7,3,3,4)
            else:
                dot(c,1+side*turn*5,4,3,5.8)
            with place(c,0,-7,1,22 if feeling=='shock' else -19 if feeling=='doubt' else 0):
                pen(c,"-16 -3/-3 -14 15 -4/-6 -7 -16 1",INK if not old else MILK)
            dot(c,3,15,10,4,PINK,69)
    pen(c,"13 5/19 12 12 13",None,1.5)
    if kind==3:
        pen(c,"7 16/-8 10 -23 32/3 19 8 24/31 17 47 24/25 5 7 16",0x605658)
    elif feeling=='joy':
        pen(c,"-6 20/14 30 34 17/23 48 10 43 0 33/-6 20",0xA35C59,1.7)
        pen(c,"-3 22/12 29 31 20/23 33 7 32 -3 22",MILK)
    elif feeling=='shock':
        dot(c,13,28,6,9,CHAR)
    elif feeling=='whisper':
        pen(c,"5 21/17 28 26 20/17 34 5 21",RED)
    else:
        pen(c,"0 31/9 22 29 24",None,2)


def _open_hand(c):
    pen(c,"-16 16/-15 -6 -34 -23/-39 -31 -27 -28/-12 -14/-24 -43/-19 -50 -12 -44/"
        "-4 -25/-7 -52/-3 -59 3 -51/6 -23/14 -44/20 -48 20 -38/17 -12/"
        "27 -26/34 -27 32 -17/26 0 14 15/-16 16",SKIN,2.4)
    pen(c,"-13 -13/8 -6 1 8",None,1.4)


def _basket(c,x,y,s):
    with place(c,x,y,s):
        pen(c,"-72 -4/-55 46 0 48/63 43 71 -4",wash((-63,0),(64,0),0x8C7970,0xCEC3BC,0x645B56),3)
        dot(c,0,-5,72,12,0x675558)
        for x in (-49,-25,8,32,48):
            dot(c,x,-12+8*sin(x),16,17,wash((x-13,-25),(x,-1),0xFFCEC0,0xAF6267))
        pen(c,"-69 -2/5 17 71 -5",None,4)


def _neighbour(c,x,y,s,kind,feeling='joy',gesture='idle',tilt=0,flip=False,turn=0):
    cloak=(0xE4E2E3,0xF8F6F4,0xCDCCCB,0x544F53,0xACBCBE,0x849999,0xB4A9A4,0xC5B8B9)[kind]
    with place(c,x,y,s,0,flip):
        for side in (-1,1):
            with place(c,side*41,258,1,-side*(17 if gesture=='wave' else 8)):
                pen(c,"-39 -11/24 0/44 119/-22 120/-39 -11",CHAR,3)
                dot(c,17,113,46,16)
        pen(c,"-30 27/-81 52 -116 28 -121 113/-123 166 -100 183 -88 212/"
            "-110 282/6 312 112 271/79 195/114 153 126 70 64 62/38 33/-30 27",
            wash((-95,48),(106,149),0x827C81,cloak,cloak,0xA49999),3.4)
        lapel=INK if kind in (0,3,5) else MILK
        pen(c,"-39 35/8 116 89 161/67 176/-46 85 -57 46/-39 35",lapel,2)
        pen(c,"45 39/27 88 -79 177/-55 187/52 106 66 58/45 39",lapel,2)
        pen(c,"-93 178/-19 196 91 171/96 201/0 227 -97 205/-93 178",INK)
        pen(c,"-75 202/3 208 66 191/-8 218 -75 202",STONE,a=191)
        with place(c,1,1,1,tilt):
            _head(c,kind,feeling,turn)
        if gesture=='give':
            _basket(c,78,129,1.14)
        if gesture=='hold':
            dot(c,4,142,88,77,RED)
            dot(c,4,142,82,71,0xED7364)
            for j in (-1,1):
                dot(c,4,142,33*j+46,69,0x96252C,129,2)
            box(c,-25,62,56,12,CHAR)
        for side in (-1,1):
            with place(c,side*89,82,1,0,side<0):
                if side==1 and gesture in ('wave','whisper','think'):
                    hand={'wave':(28,-114),'whisper':(-9,-25),'think':(-63,1)}[gesture]
                    pen(c,"-11 1/6 -38 29 4/66 34 69 66/55 118 13 95/-16 49 -11 1",cloak,3)
                    with place(c,*hand,.83,17 if gesture=='wave' else -23):
                        _open_hand(c)
                    hx,hy=hand
                    pen(c,f"11 81/{hx-19} {hy+22}/{hx+18} {hy+8}/80 66/72 104 11 81",cloak,3)
                elif gesture in ("hold","give","think"):
                    dx=68*side if gesture=='give' else 0
                    with place(c,dx,0):
                        pen(c,f"{13-dx} -21/{85-dx} 51 22 86/-49 129 -83 79/-72 41/{-dx} 8",
                            wash((0,-21),(-36,123),cloak,0x82797C),3)
                        dot(c,-71,63,26,16,SKIN)
                        pen(c,"-49 66/-80 85 -98 64",None,2)
                else:
                    pen(c,"-9 -22/61 21 56 106/8 143/-17 75 -9 -22",cloak,3)
                    dot(c,30,120,20,20,SKIN)


def _gifts(c,n):
    t=n/30
    breath=sin(t*4)
    if n<1719:
        pan=key(n,(1598,0),(1654,39),(1719,7))
        s=key(n,(1598,1.08),(1656,1.04),(1718,.76))
        _scene(c,0,640-620*s+pan,257-266*s,s)
        y=key(n,(1598,412),(1635,295),(1651,230),(1717,253))
        tilt=key(n,(1598,27),(1630,16),(1645,-12),(1656,-7),(1675,12))
        x=key(n,(1598,960),(1652,820),(1717,757))
        turn=key(n,(1598,.19),(1630,.07),(1644,-.94),(1652,-1),(1659,-1),(1674,-.45))
        girl(c,x,y+breath,s*.51,t=t,tilt=tilt,yaw=turn,
             blink=key(n,(1598,1),(1636,1),(1647,.1),(1662,0)),
             gaze=key(n,(1601,-.35),(1643,-1),(1661,-1),(1680,.35)),wounded=True)
        if n>=1664:
            u=ease((n-1664)/54)
            with place(c,640,281,2.42-u*1.67):
                for j in range(-6,7):
                    twig(c,[(153*j,-427),(154*j,-11),(153*j,430)],24,CHAR,j,201,4)
                for j in (-1,1):
                    twig(c,[(-940,j*192),(-135,j*195),(1083,j*184)],37,CHAR,j,218)
        if n>=1710:
            box(c,0,0,1280,540,MILK,231*ease((n-1710)/9))
        return
    s=key(n,(1719,1.04),(1822,.93),(1886,.98),(2009,.905))
    x=key(n,(1719,646),(1775,657),(1850,621),(1921,671),(2009,641))
    y=key(n,(1719,174),(1822,209),(1934,221),(2009,190))+breath*2
    if n<1822:
        _scene(c,1,-56+39*cos(t*1.1),-8,s)
        girl(c,x,y,.351*s,t=t,gaze=-.66,look=.63,tilt=key(n,(1736,0),(1754,-7),(1779,-11),(1798,5)),
             blink=key(n,(1764,0),(1766,1),(1769,0)),arms='candy' if n>=1784 else 'down',smile=ease((n-1781)/20))
        if n<1749:
            _child(c,1160-49*(n-1719),448+12*sin(n*.42),.86,n,"run",True)
        if n>=1731:
            xx=key(n,(1731,1223),(1750,321),(1760,340),(1777,537),(1785,504),(1804,196),(1818,-186))
            pose='run' if n>1788 else 'empty' if n>=1784 else 'give' if n>1761 else 'carry'
            _child(c,xx,348+9*sin(n*.52),.939,n,pose)
        if n<1726:
            box(c,0,0,1280,540,MILK,196*ease((1726-n)/7))
        for i in range(22):
            dx=(n-1719)*1.7
            dot(c,723+571*sin(i*3.7)-dx,(i*91+dx*(1+i%3))%605,4,2,PINK,117)
    else:
        _scene(c,2 if n<1889 else 3,-69+29*cos(t*2),-15,1.02)
        if 1882<=n<=1896:
            box(c,0,0,1280,540,MILK,177*ease((7-abs(n-1889))/7))
        girl(c,x,y,.3*s,t=t,look=.71,gaze=sin(t*5)*.74,arms='carry' if n>=1851 else 'down',
             tilt=7*cos(t*4),smile=.57)
        if n<1889:
            f=key(n,(1822,2.42),(1848,1.01),(1854,1.14),(1878,1.76))
            xx=key(n,(1822,1339),(1844,839),(1853,835),(1868,1143),(1889,1354))
            _neighbour(c,xx,185+118*sin((n-1822)*.092),f,1,'joy','give' if n<1851 else 'wave',-6,True)
        else:
            if n<1953:
                u=key(n,(1889,0),(1906,1),(1912,1),(1948,0))
                _neighbour(c,631*u-126,165+145*u,2.2-1.51*u,3,'joy','give' if n<1913 else 'idle',-4)
            if n>1914:
                _neighbour(c,key(n,(1914,1414),(1947,923),(1973,802),(2009,1496)),
                           120+149*sin((n-1916)*.039),key(n,(1914,1.65),(1945,.81),(1984,.69)),
                           2,'joy','give',-14,True)
            if n>1949:
                _neighbour(c,key(n,(1949,-215),(1973,489),(1988,514),(2006,-297)),
                           217+59*sin(n*.15),1.14,0,'joy','give',18)
                _child(c,1281-9*(n-1949),431+9*breath,.42,n,"run",True)
            for j in range(round(key(n,(1933,0),(1939,1),(1976,2),(1986,3),(1997,4)))):
                _basket(c,x+11*sin(j*5),y+69-j*29,.53+.05*j)
            if n>=1990:
                with place(c,x,y-66,.38):
                    dot(c,35,17,94,59,MILK)
                    dot(c,-36,-25,33,46,MILK)
                    for j in range(3):
                        dot(c,-49+j*14,-64,14,17,RED)
                    dot(c,-49,-39,5,5)
                    pen(c,"-66 -39/-98 -30/-68 -15",0xD69361)
                    pen(c,"65 -18/147 -72 162 -38/129 -5 91 24",INK)
            if n>=2004:
                box(c,0,0,1280,540,MILK,161*ease((n-2004)/6))


def _banner(c,x,y,s,angle,text='福'):
    with place(c,x,y,s,angle):
        w=64 if len(text)==1 else 239
        box(c,-w,-54,2*w,108,wash((-w,-54),(w,54),0xB23D43,0xFD9589,0xCB4243))
        box(c,-w+4,-49,2*w-8,2,0xFFD491)
        box(c,-w+4,47,2*w-8,2,0xFFD491)
        from xcm.v2.lettering.brush import chinese
        if text!='福':
            c.drawPath(chinese(text,86),canvas.Paint(Color=canvas.ColorBLACK))
        else:
            with place(c,0,0,.86,-3):
                pen(c,"-38 -48/-17 -34/-23 -26/-42 -42")
                pen(c,"-48 -19/-15 -24/-42 17/-24 -7/-48 -11")
                pen(c,"-32 2/-21 0/-23 42/-34 36")
                twig(c,[(-26,4),(-14,11),(-6,16)],9,INK,793)
                pen(c,"-6 -41/46 -44/49 -37/-4 -32")
                pen(c,"-2 -25/38 -28/35 -8/-3 -3/-2 -25",None,6)
                pen(c,"-8 4/42 1/40 37/-7 43/-8 4",None,7)
                twig(c,[(15,2),(16,41)],11,INK,92)
                twig(c,[(-7,22),(46,18)],9,INK,420)


def _gossip(c,n):
    box(c,0,0,1280,540,wash((0,0),(0,530),0xE6E2E2,MILK,MILK))
    if n<2666:
        # The camera travels with the rumour from one pair of neighbours to another.
        offset=key(n,(2581,-247),(2595,-196),(2598,0),(2625,0),(2631,-1085),(2665,-1085))
        with place(c,offset,0):
            _neighbour(c,671,287+6*sin(n*.31),2.06,0,'shock','idle',key(n,(2582,-17),(2600,0)),True)
            _neighbour(c,1110,144,2,3,'doubt','think',-13,True)
            _neighbour(c,1532,213,2.14,7,'shock','idle',12)
            if n>=2596:
                second=n>=2627
                xx=2075 if second else 328
                _neighbour(c,xx,254+6*sin(n*.49),2.03,5 if second else 4,'whisper','whisper',
                           18+3*sin(n*.44),second)
                for j in range(3):
                    with place(c,xx+(1-2*second)*145,278,1,j*23-21,second):
                        twig(c,[(13,0),(48+13*sin(n*.51),0)],5,INK,j,160)
        return
    if n<2696:
        zoom=key(n,(2666,2.26),(2675,2.16),(2688,1.41))
        for x in (149,1122):
            _neighbour(c,x,335,1.15,0 if x<500 else 4,'joy','hold')
        _neighbour(c,908,179,zoom*.64,1,'doubt','think' if n<2683 else 'idle',6,True,-1)
        _neighbour(c,578,170+30*sin(n*.14),zoom,2,'doubt' if n<2679 else 'joy',
                   'think' if n<2679 else 'hold',-8,False,1)
        return
    q=key(n,(2696,.51),(2704,1.02),(2714,1),(2735,1.14),(2747,2.89))
    with place(c,637,308,q):
        for j in range(17):
            angle=j*2.32
            twig(c,[(140*cos(angle),121*sin(angle)),(390*cos(angle),196*sin(angle)),
                    (633*cos(angle),375*sin(angle))],47,0xFFB34B,j,48,2)
        figures=[(-222,-167,.65,7),(-143,-178,.76,1),(9,-178,.73,4),(156,-155,.75,6),
                 (240,-113,.61,5),(-230,-78,.62,3),(157,-62,.81,0),(-85,-84,.79,2)]
        for j,(x,y,s,k) in enumerate(figures):
            _neighbour(c,x,y+5*sin(n*.2+j),s,k,'joy','wave' if j<5 else 'hold',6*sin(j*4),x>0)
        rise=key(n,(2696,70),(2711,0))
        _banner(c,-185,-101+rise,.63,-18,'年年有熊')
        _banner(c,82,-45+rise,.71,46,'团结协作')
        _banner(c,7,37+rise,.82,-36,'人间有爱')
        _banner(c,0,-213+rise,.72,42)
        _banner(c,279,28+rise,.54,35)
        _banner(c,-298,55+rise,.58,-33)
        if n>=2717:
            f=key(n,(2717,0),(2723,1),(2733,.4),(2747,1))
            for j in range(11):
                x=-311+j*82
                glow(c,x,-15+72*cos(j),159,0xFFDC80,174*f)
                with place(c,x,115,.89,15*cos(j)):
                    twig(c,[(0,0),(46,-70),(-26,-191),(18,-290)],
                         29,0xFFCB67 if j%3 else 0x89FFDD,j,230*f)


def draw(c,n):
    if n<2010:
        _gifts(c,n)
    else:
        _gossip(c,n)
