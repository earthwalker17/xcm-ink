"""Origins of Nian and Sha. All cues use display-order source frame numbers."""
from math import pi, cos, sin
from random import Random

from xcm.engine.brush import key
from .reed import (K, W, at, blade, ease, fill, grad, line, loaded, mist,
                   orb, phase, shape, sheet, spray, wash)


def _eddy(c, n):
    born = phase(n, 177, 323)
    angle = -93+125*born
    r = 3 + 280*(1-(1-born)**1.42)
    t = (n-150)*.013
    sheet(c, 0xf5f2ef)
    wash(c, 7, 0x9e9694, 27)
    # Flecks of a weathered scroll retreat into the smoke.
    rng = Random(17)
    opacity = int(155*(1-ease(n, 165, 222)))
    if opacity:
        for side in (0,1):
            at(c, 220*side-135+side*980, 40, 1, -6 if side else 8)
            for row in range(4):
                for col in range(7):
                    x, y = col*35, 155+row*56
                    orb(c, x, y, 7, 8, K, opacity)
                    blade(c, x+8, y+7, x-13, y+13, x+7, y+41, 20, K, opacity)
                    line(c, [(x-10,y+23),(x+3,y+17),(x+12,y+4)], 4, K, opacity)
            for j in range(8):
                x,y = rng.uniform(0,240),rng.choice([20,45,390,420])
                line(c, [(x+.6*i*sin(.5*i), y+.6*i*cos(.5*i)) for i in range(46)], 4, K, opacity)
            c.restore()

    # Transparent lobes stretch away from the revolving sheet of ink.
    at(c, 635-18*born, 241+24*born, 1.06, -19, .88-.11*born)
    for side in (-1,1):
        at(c, 0, 0, side, 0, 1)
        for k in range(12):
            knots = []
            for u in range(60):
                p = u/59
                v = p*10+t*2+side+.038*k
                x = 164+540*p+32*sin(v*1.7)+20*cos(v*2.7)-54*born
                y = 160*sin(v*.43)+25*cos(3*v+k*.04)+p*77*sin(t+side)
                b = (38+25*sin(k*.4+v))*sin(pi*p)**1.6
                knots.append((x,y-k*5, b))
            loaded(c, knots, K, 9+k%3*5, 6+k, 2)
            line(c, [(x,y+w) for x,y,w in knots], .55+1.7*(k%4==0), K, 63)
        spray(c, 52, 412, -64, 210, 160, 170, 6, K, 177)
        c.restore()
    # Lift the outer ink into broken, forked trails on the rising current.
    lift = ease(n,133,175)*(1-ease(n,216,292))
    if lift:
        for side in (-1,1):
            at(c,0,0,side,0,side)
            for j in range(7):
                start = .28*j + t*1.6
                curve = []
                for i in range(66):
                    u = i/65
                    a = start+4.6*u
                    q = 110+208*u+17*cos(a*6+t*3+j*.23)
                    x = q*cos(a)+u**3*(131+23*j)
                    y = q*sin(a)+u**4*(223*sin(t+j))
                    curve.append((x,y,(4+15*cos(j*2)**2)*sin(pi*u)))
                loaded(c,curve,K,150*lift,37+j,3)
                spray(c,109+j,x,y,86,44,75,6,K,174*lift)
            c.restore()
    for j in range(24):
        knots = []
        p0 = j*.69+t*.52
        rad = 40+16*j
        for i in range(78):
            p = i/77
            a = p0+4.3*p+1.5*(1-born)*p
            ripple = sin(7*a+t*4+j)*5 + sin(3*a-t)*12
            q = max(30,rad+(p-.4)*(100+135*(1-born))+ripple)
            q = max(q, r+4)
            knots.append((q*cos(a), q*sin(a), (8+23*sin(2*a+j)**2)*sin(pi*p)))
        if j in (4,7,14,18):
            loaded(c, knots, K, 220 if j!=18 else 84, j)
        else:
            loaded(c, knots, K, 18 if j>7 else 78, j, 3)
            line(c, [(x,y) for x,y,_ in knots], 1.3, K, 81)

    # Ink and paper trade places at the two centres of curvature.
    if r > 5:
        at(c, 0, 0, r/200, angle)
        orb(c, 0,0,202,202,K)
        orb(c, 0,0,196,196,W)
        shape(c,(-199,0,-199,-265,199,-265,199,0,
                 199,135,0,132,0,0,0,-133,-199,-134,-199,0))
        for k in range(14):
            f = k*.055
            band = []
            for i in range(81):
                a = i*pi/80
                q = 100-f*90+6*sin(5*a+2*t+f*4)
                band.append((100+cos(a)*q,sin(a)*q, (4+11*sin(4*a+f+t)**2)*sin(a)))
            for i in range(64):
                a = pi+i*pi/67
                q = 100+f*90
                band.append((-100+q*cos(a-pi), q*sin(a), 9*cos(i*pi/128)))
            loaded(c, band, W, 12+(k%4)*4, k, 1)
        for i in range(9):
            band=[]
            for k in range(90):
                a=i*1.7+k*.048+sin(3*t+i)
                q=198+i*4+5*sin(7*a+i)+3*sin(11*a+t)
                band.append((q*cos(a),q*sin(a),14*sin(pi*k/90)**.5))
            loaded(c,band,K,183-i*17,51+i,3)
        orb(c, 100,0,30,34,W)
        orb(c,-100,0,40,45,K)
        c.restore()
    c.restore()
    if n<180:
        sheet(c, 0x07040a, 240-240*phase(n,100,179)**2)
    if n>313:
        sheet(c, W, 230*ease(n,313,354))


def _skull(c,x,y,s,turn,col,opacity=255):
    at(c,x,y,s,turn)
    shape(c,(-33,0,-52,-67,51,-58,33,-3,43,6,23,0,19,18,
             11,41,-14,26,-18,23,-29,5,-41,13,-33,0),col,opacity,2)
    for side in (-1,1):
        orb(c,side*16,-8,11,13,0x080709,opacity)
    fill(c,[(0,-6),(-8,10),(7,9)],K,opacity)
    for j in range(6):
        line(c,[(-14+5*j,19),(-11+5*j,30)],2,K,opacity)
    line(c,[(-19,23),(0,20),(19,23)],2,K,opacity)
    line(c,[(4,-42),(12,-29),(6,-31),(20,-16)],1,K,opacity)
    c.restore()


def _grave(c,n):
    travel = phase(n,327,419)
    if n<354:
        _eddy(c,n)
        sheet(c,0xf5f0ea,255*ease(n,333,354))
    else:
        grad(c,[0xf5f2ec,0xd9d4d3,0xeae8e4])
    wash(c, 22, 0xa49995, 36)
    near = ease(n,345,380)
    bend = 465-730*travel
    for i in range(2):
        y0 = 262+i*110+209*ease(n,382,401)
        ribbon = []
        for j in range(100):
            a = j*.043-2.09
            x = 696+200*near+875*a+128*sin(a)+bend
            y = y0+73*sin(x*.006+travel*5)+80*cos(a)-49
            ribbon.append((x,y,(120+i*42)*(.93+.07*sin(5*a))))
        loaded(c,ribbon,0x201d22, int(213*ease(n,323,350)),62+i,32)
    if n<407:
        rng = Random(35)
        for i in range(22):
            x = (i*202+1450*travel)%1630-190
            y = 290+80*sin(x*.006+travel*5)+rng.uniform(-55,127)+210*ease(n,379,408)
            s = rng.uniform(.42,1.36)
            _skull(c,x,y,s,rng.uniform(-32,32),0x302e31,int(245*ease(n,333,348)))
        t = phase(n,339,397)
        # The near skull sinks as the next figure surges into its place.
        if 345<=n<371:
            _skull(c,777-12*(n-357),key(n,(345,584),(355,367),(365,546),(371,831)),
                   3.2+.13*(n-345),12-2*(n-356),0x514e51)
        x=key(n,(339,-442),(352,271),(359,112),(365,259),(375,658),(381,829),(393,419))
        y=key(n,(339,781),(352,337),(359,252),(367,90),(373,19),(381,193),(385,839),(394,1519))
        scale=key(n,(339,.76),(352,1.48),(364,2.9),(376,4.19),(383,5.23))
        turn=key(n,(339,-21),(355,18),(363,28),(376,13),(382,47),(394,125))
        at(c,x,y,scale,turn)
        for side in (-1,1):
            line(c,[(0,128),(side*44,23),(side*110,-17),(side*178,-82)],14)
            line(c,[(0,128),(side*44,23),(side*110,-17),(side*178,-82)],6,0x545053)
            for d in range(5):
                line(c,[(side*174,-79),(side*(178+d*5),-111+d*4),(side*(171+d*9),-123+d*2)],3)
            for y in range(30,111,17):
                shape(c,(0,y,side*54,y-15,side*40,y+14,0,y+16), K, 255,-9)
        _skull(c,0,0,1.15,16*t,0x575457,int(255*ease(n,338,350)))
        for side in (-1,1):
            blade(c,side*6,-49,side*47,-42,side*39,0,4,K,198)
            for d in range(6):
                blade(c,side*(d*4+9),11,side*24,24,side*22,35+d,1.6,K,122)
        spray(c,73,36,-14,43,26,191,2.4,K,192)
        c.restore()
        spray(c, 54, 610+370*t, 212, 456, 144, 350, 8)
        wash(c,21,0x150f17,51,-180-201*t,-10,1805,779)
    if n>=393:
        at(c,1432-1560*ease(n,393,430),230)
        loaded(c,[(i*19,8*sin(i*.07),i**.6*4) for i in range(110)],K,200,4,27)
        c.restore()
        mist(c,700,670,1310,520,W,237)
        sheet(c, W, 236*ease(n,403,438))


def _petal(c, x, y, scale, angle, strength=149):
    at(c,x,y,scale,angle)
    shape(c,(0,0,-48,-55,-5,-65,9,-121,1,-87,57,-30,0,0),K,strength)
    for j in range(4):
        blade(c,0,0,13-j*8,-38,8,-115-j*3,2,W,45)
    c.restore()


def _rebirth(c,n):
    if n<434:
        _grave(c,n)
    else:
        grad(c,[0xe7e3e1,0xf1eded,0xd6d2d2])
    wash(c, 23, 0x988f93, 45)
    flow = phase(n,406,475)
    flight = ease(n,460,514)
    rise = 360+201*ease(n,455,496)-147*sin(flow*3)
    rng = Random(25)
    for j in range(49):
        x = rng.uniform(-300,1680)+483*flow-280
        y = rise+380+rng.uniform(-116,172)+260*flight
        d = rng.uniform(-232,232)
        size = rng.uniform(140,420)
        blade(c,x,y,x+.32*d,y-.76*size,x+d,y-size*.92,rng.uniform(9,29),
              K if j%4 else W, rng.randint(44,243))
    s = .57+flow*.87
    x = 784+246*sin((n-407)*.097)
    y = rise+63
    if n<494:
        blade(c,x+70*s,730,x+42*s,y-24,x,y+12,14,K,198)
        for i in range(6):
            _petal(c,x,y,s*(.78+.16*sin(i*8)),i*35-78,150)
        mist(c,x,y,67,63,W,202)
    for j in range(14):
        a = rng.uniform(0,2*pi)
        p = phase(n,458+j*1.4,519+j*1.4)
        if p:
            x1 = 800+820*sin(a)*p-500*p*p
            y1 = 289+618*cos(a)*p-221*sin(p*3)
            _petal(c,x1,y1,.8*p+.45*sin(p*pi),p*300+a*44,129*(1-ease(n,498,510)))
    if n>496:
        sheet(c,W,145*ease(n,496,516))
        mist(c, 640, 260, 550, 170, 0x605b59, 121*ease(n,496,514))


def draw(c,n):
    if n < 327:
        _eddy(c,n)
    elif n < 406:
        _grave(c,n)
    elif n < 510:
        _rebirth(c,n)
        if n>=502:
            from .battle import _gust
            _gust(c,n)
    elif n < 789:
        from .battle import combat
        combat(c,n)
    else:
        from .sha import disaster
        disaster(c,n)
