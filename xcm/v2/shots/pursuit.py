"""The changing ink planes from the first swing of the mane to the impact."""

from math import cos, hypot, sin, pi
from random import Random

from xcm.engine.brush import box, ease, key, place
from xcm.engine.canvas import Path
from xcm.v2.characters import pounce
from xcm.v2.characters.fugitives import chase, valley
from xcm.v2.characters.nian import INK
from xcm.v2.characters.strokes import K, W, bloom, hair, mark, mix, shape, wash

SOOT = 0x050208


def _drag(c, knots, weight, ink, seed, alpha=255, load=.8):
    """Widen at the turn, then lift. Fibres stay on the same side of the stroke."""
    rng = Random(seed)
    a,b,d,e,f,g,h,k = knots
    guide = []
    for i in range(73):
        t = i/72
        u = 1-t
        x = a*u**3 + 3*d*t*u*u + 3*f*t*t*u + h*t**3
        y = b*u**3 + 3*e*t*u*u + 3*g*t*t*u + k*t**3
        dx = (d-a)*u*u + 2*(f-d)*u*t + (h-f)*t*t
        dy = (e-b)*u*u + 2*(g-e)*u*t + (k-g)*t*t
        jig = .052*sin(17*t+seed) + .028*cos(31*t+seed)
        width = weight*(.5*load + .55*sin(pi*t)+jig)*u**.45
        r = width/max(.1,hypot(dx,dy))
        guide.append((x,y,-dy*r,dx*r))

    def edge(at, rough):
        pts = []
        for j,(x,y,dx,dy) in enumerate(guide):
            offset = at + rng.uniform(-rough,rough) + .09*sin(.19*j+seed)
            pts.append((x+dx*offset,y+dy*offset))
        return pts

    for radius, opacity in ((1.22,.12),(.98,.29),(.75,1)):
        pts = edge(-radius,.055) + edge(radius,.077)[::-1]
        mark(c,Path().addPoly(pts,True),ink,a=alpha*opacity)
    for j in range(14):
        sign = (-1)**j
        strand = edge(sign*rng.uniform(.54,1.4),.049)
        end = rng.randint(38,73)
        mark(c,Path().addPoly(strand[rng.randrange(19):end],False),ink,
             rng.uniform(.6,3.6),alpha*rng.uniform(.29,.87))


def curtain(c,n):
    """Catch the temple on the second stroke. Leave the eye in the light."""
    if n==2346:
        _drag(c,(-107,464,127,367,211,297,432,181),75,SOOT,8)
        _drag(c,(47,666,213,591,423,493,656,321),87,SOOT,21)
        return
    if n < 2349:
        with place(c,-47,0):
            for i,(x,y,u,v,w) in enumerate(((-101,320,615,-22,22),
                    (-81,410,771,-50,116),(-91,641,1104,-117,131),
                    (210,674,1059,-121,158),(533,678,1016,155,36))):
                _drag(c,(x,y,x+312,y-23,u-115,v+95,u,v),w,SOOT,121+i)
        return
    # After the cut the brush runs in the opposite direction. The outside
    # bundles lift first while one heavy stroke still covers the shoulder.
    retreat = key(n,(2349,0),(2351,1),(2353,.84),(2354,0))
    release = n>=2354
    for i,(x,y,end,w) in enumerate(((593,-179,-321,108),(822,-138,-205,109),
            (1001,-79,-242,208),(1065,-131,101,175),(1410,-92,506,206))):
        if release and i in (0,1):
            continue
        shift = 95*retreat*(1 if i%2 else -1) - (132 if release else 0)
        target = end+shift+(166 if release else 0)
        width = w*(1+.24*retreat)*(.68 if release else 1)
        _drag(c,(x+shift,y,x-110,109,target+404,375,target,677),
              width,SOOT,232+i,111 if n==2355 else 255)


def unravel(c,n):
    """Three held arrangements turn a dark knot into windblown curls."""
    if n<2326:
        position = 733,295,1,0,False
    elif n<2328:
        position = 622,216,1,-17,True
    else:
        position = 593,135,1,-48,True
    with place(c,*position):
        bloom(c,0,20,240,0x28232C,252)
        # The roots share a half tone. Separate each lock once it leaves
        # the crown, with longer pulls through the shadow under the jaw.
        for j,(x,y,u,v,r,s,m,h,w) in enumerate((
                (0,15,20,-184,-80,-216,-188,-141,24),
                (-12,15,-88,-220,-211,-110,-300,27,46),
                (33,11,-57,-228,115,-198,143,-135,35),
                (7,-23,178,-151,105,96,239,162,63),
                (87,-38,276,62,47,215,209,289,101),
                (9,-57,214,82,-14,193,98,463,171),
                (26,-59,46,163,-137,360,-46,514,194),
                (-22,-74,-86,131,-72,348,-429,446,177),
                (-57,-51,-273,137,-96,411,-626,327,160),
                (-88,-31,-223,238,-585,283,-864,35,135),
                (-114,-61,-282,175,-479,-84,-617,84,40),
                (-71,-23,-387,250,-540,44,-487,-8,31))):
            if n>=2326 and j>=4:
                m -= 60*j
                u -= 20*j
                r -= 43*j
                h += 225*cos(j*3)
                v += 194*sin(2*j)
                s -= 182*sin(2*j)
                w *= .6
            points = (x,y,u,v,r,s,m,h)
            if w>90:
                _drag(c,points,w,0x4B444D,419+j)
            _drag(c,(x,y,u-37,v+17,r+23,s+13,m,h),w*.49,K,22+j,244,.26)
            hair(c,(x,y,u+41,v,r+5,s,m+42,h-50),K,12,2,170)
        _drag(c,(0,-62,-14,-113,45,-159,24,-211),21,K,4)
        _drag(c,(-32,-64,-166,-157,-149,123,-372,32),19,K,5)
        _drag(c,(107,-52,202,-75,217,133,285,45),21,K,6)



def _hills(c,n,night=0):
    rng=Random(721)
    cloud = 0x5F585D
    floor = mix(0xF3EBE2,0x353139,night)
    box(c,0,0,1280,540,wash(0,43,0,464,floor,W,floor))
    for i in range(11):
        x=rng.uniform(-40,1340)
        y=rng.uniform(15,271)
        r=rng.uniform(98,208)
        with place(c,x,y,r*.01):
            mark(c,"-127 135 Q-100 84 -73 75 Q-65 71 -58 38 L-49 43 Q-46 49 -18 1 "
                 "Q-7 -17 17 14 L38 45 L45 36 L59 74 L111 121Z",
                 wash(0,0,0,155,cloud,0xABA4A6,W),a=55+9*i)
            hair(c,(-8,-3,-24,52,-45,38,-109,125),cloud,13,2,51)
    for i in range(9):
        x=i*162-14
        y=295+41*sin(i)
        with place(c,x,y,1+.21*sin(i*5)):
            mark(c,"-71 15 L-34 -25 L38 -24 L73 8 L34 9 L3 -14 L-23 13Z", K, a=157)
            mark(c,"-42 18 L23 12 L23 68 L-42 57Z",W,a=130)
            mark(c,"-11 14 L2 13 L3 46 L-10 48Z",INK,a=110)
    for i in range(3):
        hair(c,(-17,408+i*53,523,284+i*54,739,490+i*71,1420,311+i*67),INK,32+i*13,2,93)


def ridge(c,x,y,size,seed):
    # A dry left edge and a wet foot let the cliff dissolve into the valley.
    rng=Random(seed)
    with place(c,x,y,size):
        shade=wash(-83,28,37,212,0x544D52,0x8C8587,0xE9E5E4)
        for i in range(12):
            w=rng.uniform(37,133)
            h=rng.uniform(-11,31)
            dx=rng.uniform(-34,13)
            mark(c,f"{dx-w} 197 Q{dx-w*.35} 107 {dx-25} {h+38} Q{dx-14} {h-21} "
                 f"{dx+11} {h} C{dx+62} 73 {w*.46} 124 {w+25} 214Z",shade,a=23)
        for i in range(10):
            v=rng.uniform(-60,24)
            hair(c,(v,51+3*i,v-19,58,v-22,125,v-72,202),shade,13,2,33)


def roar(c,n):
    box(c,0,0,1280,540,wash(0,0,0,489,0x756C68,0xE0D7D2,W,0xC2BDBC))
    for i in range(9):
        ridge(c,25+162*i,22+73*cos(i*4),1.57+.44*sin(i),67+i)
    pounce.rear(c,n)
    for j in (-1,1):
        for k in range(3):
            y=432+88*k+92*ease((n-2364)/2)*(1-ease((n-2370)/5))
            hair(c,(642+770*j,y-173,641+483*j,y,563+356*j,y+77,576-j*328,y+14),
                 K,133,4,202)
            if n<2387:
                h=k*212
                hair(c,(642+j*710,h,561+j*530,h+128,724+j*339,h-58,668+j*256,h+86),
                     W,63,4,196)
    if n<2359:
        return
    if n<2390:
        bloom(c,658,433,282,W,104)
    valley(c,n)
    if n>=2406:
        box(c,0,0,1280,540,INK,64*ease((n-2406)/4))


def road(c,n):
    z=key(n,(2411,1.21),(2429,.95),(2457,1.15),(2473,1.01),(2483,.56),
          (2496,1.14),(2510,1.68),(2520,1))
    angle=key(n,(2411,-21),(2422,-5),(2450,0),(2470,4),(2481,17),(2498,-13),(2510,0))
    box(c,0,0,1280,540,wash(0,0,0,540,0x3F3B46,0x908D8F,0xE1DADA))
    with place(c,640,218,z,angle):
        c.translate(-640,-221)
        if n<2472:
            box(c,-418,-331,2118,1312,wash(0,-36,0,530,0x312D36,0x999294,0xFAF5F3,0xDDD9D9))
            for i in range(7):
                ridge(c,171*i-116,68+144*sin(i*.43),1.71,114+i)
            bloom(c,645,369,384,W,125)
        else:
            _hills(c,n,.65)
        for i in range(4):
            hair(c,(-70,450+i*51,252,579,496,411,1424,354+i*71),INK,64,2,85)
        if 2472<=n<2513:
            for j in (-1,1):
                with place(c,640,271,1,flip=j<0):
                    for i in range(4):
                        reach=1.03+i*.81
                        with place(c,96*reach**1.83,12+49*reach,reach):
                            shape(c,"-51 -49 L63 -53 L70 71 L-44 37Z",0x91878A)
                            mark(c,"-73 -49 L-50 -71 L31 -88 L93 -59 L51 -57 L-39 -11Z")
                            mark(c,"-47 -13 L-47 47 M21 -36 L28 51 M40 58 L37 -36 "
                                 "M-27 -11 L-25 15 M-11 -21 L-11 21",K,3)
    box(c,0,0,1280,540,K,79)
    if n<2428:
        u=ease((n-2411)/17)
        hair(c,(256+1022*u,-42+399*u,935,117,582,109,-176,279),K,111,3)
    if 2417<=n<2470:
        pounce.pursuit(c,n)
    if n<2472:
        chase(c,n)
    if 2508<=n<2548:
        # Following the stroke into the sky, the distant ridge drops away.
        a=key(n,(2508,0),(2512,1),(2518,.71),(2538,.5),(2547,0))
        box(c,0,0,1280,540,wash(0,0,0,540,0x484449,0xACA7AD,0x79757C),255*a)
        for j in range(14):
            bloom(c,99*j,172+102*cos(.57*j),219,0xE2DDDF,a*87)
    if 2470<=n<2511:
        a=key(n,(2470,23),(2484,-91),(2505,7),(2512,86))
        x=640+390*sin(.24*(n-2470))
        with place(c,x,209,1,a):
            hair(c,(1103,49,481,333,-33,-429,-301,175),K,137,3)
            hair(c,(1205,-23,531,360,-42,-475,-296,126),K,15,2,140)
    if 2513<=n<2527:
        u=ease((n-2513)/7)
        load=1-ease((n-2520)/5)
        hair(c,(689,-180,788,120,577,330,622,802*u-140),K,202,3,255*load)
        for j in range(28):
            with place(c,645,448,max(.08,u),j*7-97):
                hair(c,(0,0,17,-76,14,-216,8,-254+88*sin(j)),K if j%3 else W,38,2,255*load)
        bloom(c,642,494,314*u+1,W,238)
    if 2520<=n<2535:
        pounce.emerge(c,n)
