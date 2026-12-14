"""Nian from the sickbed to the valley. Distances are in the standing drawing."""

from dataclasses import dataclass
from math import atan2, cos, degrees, hypot, pi, radians, sin

from xcm.engine.brush import place, key, ease
from .nian import _locks
from .portrait import face
from .strokes import K, W, RED, hair, mark, shape, oval, wash

INK = 0x28252E
SKIN = 0xFFFAF6
CLOUD = 0x88848A


@dataclass(frozen=True)
class Stance:
    # Head is the origin. The clavicle and the pelvis are independent lines.
    shoulder: tuple[float,float]
    hips: tuple[float,float]
    slope: float
    elbows: tuple
    wrists: tuple
    hem: float = 0

    def socket(self,side):
        x,y = self.shoulder
        return x+54*side,y+side*self.slope+12


def _skirt(c,pose):
    with place(c,*pose.hips):
        sweep = pose.hem
        shape(c,f"-34 2 C-81 74 -46 98 {-117+sweep} 273 "
              f"Q{sweep} 319 {139+sweep} 282 C75 160 80 81 34 0Z",
              wash(-59,37,86,212,INK,0x625D62,INK),2.1)
        for side in (-1,1):
            with place(c,flip=side<0):
                k = sweep*side
                shape(c,f"13 6 C31 94 {44+k} 179 {33+k} 302 "
                      f"Q{83+k} 262 {144+k} 298 C{93+k} 211 78 62 34 -2Z",
                      wash(24,4,99,241,0x68767A,0x849797,0x59696C),2.4)
                hair(c,(6,12,26,115,31+k,159,22+k,277),K,5,2,188)
                hair(c,(38,14,79,116,68+k,206,119+k,261),INK,4,2,161)
                hair(c,(29,28,32,93,65+k,201,79+k,240),W,6,1,37)


def _bodice(c,pose,wound):
    sx,sy = pose.shoulder
    hx,hy = pose.hips
    with place(c,sx,sy):
        x,y = hx-sx,hy-sy
        d = pose.slope
        cloth = wash(-47,23,24,y+7,W,0xBBC3C6,0x788587)
        outline = (f"{-sx-11} {18-sy} Q-14 -4 -17 0 Q-26 4 -56 {-d} "
                   f"C-44 49 {-48+.68*x} {y-50} {x-34} {y+5} Q{x} {y+29} {x+34} {y+4} "
                   f"C{x+39} {y-41} {44+.22*x} 64 56 {d} Q26 5 15 -3 "
                   f"Q{15-.5*sx} {32-sy} {12-sx} {14-sy}Z")
        shape(c,outline,W if wound else cloth,1.7)
        if wound:
            for j in range(5):
                v = .37+.136*j
                a,b = x*v,y*v
                r = 47-12*v
                hair(c,(a-r,b-d,a-23,b+10,a+19,b+8,a+r,b+d-8),INK,2.1,2)
            shape(c,f"-37 {-d} Q-38 18 1 58 L13 38 Q-16 14 -17 0Z",W,1.1)
            shape(c,f"54 {d} Q4 -14 {-39+.67*x} {y*.49} L{-37+.72*x} {y*.72} "
                  f"Q3 28 64 {d+2}Z",W,1.7)
            hair(c,(53,d+1,22,9,-28,37,-37+.62*x,y*.63),INK,2,2)
            hair(c,(-27,-d,-23,19,-11,25,3,39),CLOUD,1,2)
            return
        for side in (-1,1):
            with place(c,flip=side<0):
                slope = side*d
                mark(c,f"0 10 Q1 -4 {12-side*sx*.3} -14 L16 -4 Q11 7 0 10",0x625E65)
                shape(c,f"18 0 Q47 {4+slope} 75 {-10+slope} "
                      f"Q79 {1+slope} 64 {14+slope} Q51 {40+slope} 24 36",
                      wash(33,-8,57,38,W,0xCFD2D5,0xACB3B6),1.1)
                hair(c,(74,slope-10,55,0,68,35+slope,23,36),K,5,2)
                hair(c,(47,slope+2,31,13,65,13,32,28),CLOUD,1.7,2)
                hair(c,(24,1,23,30,18+x*side*.4,60,x*side*.6,78),INK,1.1,1)
                hair(c,(16,4,16,26,14,33,x*side*.54,69),W,2,1,163)
        with place(c,x*.42,37,.93,-degrees(atan2(x,y))):
            mark(c,"-1 -3 C-5 -11 -16 -6 -10 3 L0 23 L9 4 Q17 -9 4 -6Z",W)
            for j in (-1,1):
                hair(c,(0,5,j*17,-16,j*14,3,j*7,12),W,2,2,219)
            oval(c,0,44,6.6,8,0xBAB8B6)
            oval(c,0,44,6.6,8,INK,165,1)
            hair(c,(15,41,23,30,35,22,41,34),CLOUD,1.5,2)
            hair(c,(15,50,22,42,26,39,37,40),CLOUD,1.4,2)
        with place(c,x,y,1,-d*.85):
            shape(c,"-36 -13 Q-18 -10 0 8 Q14 -9 36 -15 L34 5 "
                  "Q16 11 1 27 Q-15 11 -34 6Z",W,2)
            for side in (-1,1):
                with place(c,flip=side<0):
                    mark(c,"3 17 L30 2 L30 -6 L14 2 L13 7 L24 1 L24 4Z")
                    hair(c,(5,9,10,0,23,-8,36,-11),INK,1.6,1)


def _segment(c,a,b,upper,wrap=False):
    x,y = a
    dx,dy = b[0]-x,b[1]-y
    length = max(1,hypot(dx,dy))
    with place(c,x,y,1,-degrees(atan2(dx,dy))):
        u = length*.42
        if upper:
            shape(c,f"-12 3 C-11 -15 9 -21 13 -2 Q14 {u} 11 {length} "
                  f"Q0 {length+17} -11 {length} C-12 {u+11} -15 {u} -12 3Z",
                  wash(0,0,3,length,0xE4CBC2,SKIN,W),1.65)
            hair(c,(-12,2,-16,u,-10,length-19,-10,length),INK,2,2)
            if wrap:
                shape(c,f"-13 {u*.6} Q-1 {u*.8} 13 {u*.6} L11 {length-9} "
                      f"Q1 {length-4} -11 {length-9}Z",W,1)
                for j in range(4):
                    h = u*.66+(length*.67-10)*j/4
                    hair(c,(-12,h,-4,h+6,6,h+3,12,h+2-j*2),INK,1.7,2)
            return
        cuff = wash(-11,3,13,length,0x71676A,0x201C24,K,0x4A4549)
        shape(c,f"-10 -3 Q0 -16 11 -4 Q16 {u} 8 {length+4} "
              f"L-8 {length+4} Q-16 {u} -10 -3Z",W if wrap else cuff,1.65)
        if wrap:
            for v in (.15,.36,.58,.82):
                hair(c,(-11,v*length,1,v*length+6,4,v*length+6,12,v*length-3),INK,1.6)
        else:
            mark(c,"-11 1 Q-1 9 0 19 Q6 4 11 0 Q10 -14 -6 -12Z",SKIN)
            hair(c,(-10,1,-5,4,-1,10,0,19),K,2.2,2)
            hair(c,(11,2,4,5,1,15,0,19),K,1.9,2)
            hair(c,(-10,8,-10,u,-4,length-10,-8,length),W,1.6,2,119)
            hair(c,(-9,length-6,1,length-1,7,length-8,10,length-14),W,1.8,1,185)


def _relaxed(c):
    shape(c,"-7 -2 Q-16 14 -13 27 Q-9 30 -6 16 L-5 37 Q-4 47 0 39 "
          "Q4 49 6 36 Q10 41 11 26 Q14 17 7 -1Z",SKIN,1.35)
    hair(c,(0,42,-2,38,-1,24,-1,18),K,1.25)
    hair(c,(6,36,6,34,5,27,4,19),K,1.2)
    hair(c,(9,30,9,25,8,20,7,17),K,1)


def _candy(c):
    with place(c,0,0,1,16):
        mark(c,"0 -98 L0 31",0x664A43,2.3)
        for j in range(6):
            y=-22-13*j
            oval(c,0,y,6.1,7.2,wash(-6,y,6,y,0xB14950,0xED8E8A,0xC6545A))
            oval(c,-1.5,y-3,1.6,1.3,W,201)
    shape(c,"-8 6 C-17 -16 -7 -19 -2 -11 Q15 -14 10 -7 Q16 -3 10 1 "
          "Q12 5 8 6 Q10 14 -6 13Z",SKIN,1.5)
    mark(c,"-1 -6 L10 -7 M0 0 L10 0 M-2 6 L8 6",INK,1.2)


def _palm(c):
    shape(c,"-9 2 Q-21 -39 -14 -37 L-9 -23 Q-10 -52 -4 -43 L-2 -24 "
          "Q1 -55 4 -42 L4 -22 Q10 -46 11 -34 L9 -14 Q28 -30 15 -11 "
          "L7 2Z",W,1.4)
    hair(c,(-6,-20,-6,-18,1,-18,5,-12),K,1.3)


def _hamper(c,n):
    for x in (-52,-23,5,33,54):
        y = -5+5*sin(x)
        oval(c,x,y,16,14,wash(x,y-14,x,y+6,0xEDC3B8,0xC5807D))
        oval(c,x,y,16,14,K,212,1.3)
        hair(c,(x,y-12,x-6,y-2,x+3,y-18,x+8,y-18),INK,1.3)
    shape(c,"-79 0 Q-74 53 1 55 Q66 52 79 0Z",
          wash(-71,7,77,28,0x514B52,0xB9ABA9,0x887D7D,0x61585D),2.2)
    shape(c,"-82 -1 Q-26 -12 82 -3 L81 5 Q-8 0 -82 8Z",0xA89B97,2)
    for j in (-3,-2,2,3):
        with place(c,j*18,8,1,j*4):
            hair(c,(1,0,-2,11,3,21,0,27),K,1.3,1)
            for i in range(3):
                mark(c,f"-6 {4+i*6} L5 {3+i*6}",INK,1,130)
    if n>=1908:
        shape(c,"-55 -13 Q-31 -40 26 -31 L61 -16 Q40 -3 0 -7Z",0xC5BCB8,1.5)
        hair(c,(-42,-18,-26,-8,5,-28,51,-21),INK,1.6,2)
    for j,arrival in enumerate((1937,1967,1979,1986)):
        if n<arrival:
            break
        with place(c,6*sin(7*j+n*.18),-23-j*29,1,-11*sin(j*4+n*.14)):
            shape(c,"-74 -14 Q-8 -23 69 -9 L68 15 Q21 9 -72 14Z",
                  wash(-66,-8,56,14,0x5F585C,0xB1A8A6,0x6D6164),2)
            mark(c,"-62 0 Q42 -5 61 5 M-26 -15 Q-29 4 -22 11 M-20 -13 L-18 13",INK,1.5)
    if n>=1986:
        for i in range(4):
            hair(c,(-46,-81,-121,-114,-128,-191+32*i,-184,-148+25*i),INK,4,2)
            for j in range(4):
                oval(c,-170+11*j,-150+23*i+8*sin(j),5,4,RED,180)
        with place(c,-14,-133,1,-7):
            shape(c,"-21 0 Q-31 -24 -13 -31 Q-2 -34 6 -19 L39 -11 L59 -19 "
                  "Q60 10 23 9 Q-10 8 -21 0Z",W,1.9)
            mark(c,"-27 -24 L-39 -22 L-26 -19Z M32 0 Q22 -18 57 -6 Q41 -2 32 0")
            for j in range(3):
                oval(c,-21+j*5,-30,4,5,RED)
            oval(c,-19,-24,2,2,K)


def _grip(c):
    shape(c,"-7 0 Q3 -12 19 -14 Q23 -8 12 -5 C20 -3 28 -11 33 -7 "
          "L19 0 Q36 -4 34 1 Q28 7 16 8 Q23 16 6 11 L-6 9Z",W,1.45)
    hair(c,(15,1,19,1,28,-2,33,0),INK,1.1)
    hair(c,(12,5,18,5,24,4,28,4),INK,1.1)


def _support(load,side):
    x,y,angle = load
    a = radians(angle)
    return x+side*53*cos(a)-40*sin(a),y+side*53*sin(a)+40*cos(a)


def _actor(c,n,pose,*,tilt=0,yaw=0,blink=0,gaze=0,look=.35,smile=0,mouth=0,
           wound=False,load=None,candy=False,stop=False,glow=0,wind=0):
    t=n/30
    with place(c,0,0,.356,tilt):
        _locks(c,t,wind,glow,True,yaw)
        if not glow:
            for side in (-1,1):
                with place(c,flip=side<0):
                    lift = sin(t*4+side)*29
                    hair(c,(93,27,146,179,267,307,357,155+lift),K,104,2)
                    hair(c,(92,49,124,243,287,302,349,171+lift),0x706979,34,1,136)
                    hair(c,(113,56,181,155,355,93,352,297+lift),K,61,2)
                    hair(c,(106,26,152,178,287,240,324,121+lift),K,19,2)
    if not wound:
        _skirt(c,pose)
    for side,elbow in zip((-1,1),pose.elbows):
        _segment(c,pose.socket(side),elbow,True,side<0)
    _bodice(c,pose,wound)
    with place(c,0,0,.356,tilt):
        _locks(c,t,wind,glow,turn=yaw)
        face(c,t,blink=blink,gaze=gaze,look=look,glow=glow,scars=wound,
             smile=smile,mouth=mouth,wind=wind,yaw=yaw,pitch=.6*look)
        if wound and yaw<-.8:
            turn = ease((-yaw-.8)/.2)
            hair(c,(-78,-121,-133,-84,-67,71,-128,103),K,11,2,237*turn)
            hair(c,(-89,-144,-164,-66,-85,26,-162,7),K,34,2,233*turn)
            hair(c,(-81,-112,-112,-52,-95,7,-37,67),K,4.2,2)
            hair(c,(-77,-111,-87,-47,-65,21,-105,36),K,55,2,248*blink)
    for i,(elbow,wrist) in enumerate(zip(pose.elbows,pose.wrists)):
        _segment(c,elbow,wrist,False,wound)
        if load:
            continue
        with place(c,*wrist):
            if i==0 and candy:
                _candy(c)
            elif i==0 and stop:
                _palm(c)
            else:
                a = -degrees(atan2(wrist[0]-elbow[0],wrist[1]-elbow[1]))
                with place(c,0,0,1,a*.76,flip=i==0):
                    _relaxed(c)
    if load:
        with place(c,*load[:2],1,load[2]):
            _hamper(c,n)
            for side in (-1,1):
                with place(c,side*53,40,1,side*-12,flip=side>0):
                    _grip(c)


def waking(c,n):
    a = key(n,(1598,0),(1618,.21),(1636,1))
    twist = key(n,(1627,0),(1636,.47),(1645,1),(1659,1),(1668,.58),(1690,.14))
    rise = key(n,(1663,0),(1719,1))
    x = key(n,(1598,938),(1614,931),(1625,924),(1637,829),(1645,810),
            (1654,804),(1668,767),(1718,746))
    y = key(n,(1598,405),(1613,377),(1625,345),(1639,305),(1644,287),
            (1661,286),(1670,292),(1718,279))
    sx = 3+24*twist
    sy = 16+30*a+2*sin(n*.13)
    left = (-57-17*twist-12*rise,122+24*a)
    right = (92+17*twist,108+41*a)
    pose = Stance((sx,sy),(4+52*twist,sy+134),9-16*twist,
                  (left,right),((-74+66*a,213),(151-14*a,242)))
    yaw = key(n,(1598,-.14),(1627,-.08),(1637,-.3),(1644,-.93),(1651,-1),
              (1659,-1),(1665,-.29),(1681,-.18),(1704,0))
    with place(c,x,y,1.52-.05*a-.35*rise):
        _actor(c,n,pose,wound=True,tilt=key(n,(1598,15),(1614,-3),(1635,-16),
               (1645,-7),(1652,-1),(1667,-14),(1693,1)),yaw=yaw,
               blink=key(n,(1619,1),(1624,0),(1648,0),(1653,1),(1662,0)),
               gaze=key(n,(1620,-.6),(1644,-1),(1664,-.86),(1692,.35)),look=.65,
               mouth=key(n,(1617,0),(1626,1),(1638,.7),(1645,0),(1676,.39)))


def sweet_pose(n):
    recoil = key(n,(1765,0),(1773,1),(1783,1),(1791,0))
    take = key(n,(1782,0),(1785,.44),(1789,1))
    interest = key(n,(1734,0),(1747,1),(1765,1),(1772,.07),(1787,0))
    s = key(n,(1719,1.06),(1747,1),(1819,.92))
    breath = 2*sin(n*.17)
    sx,sy = 14*interest-6*recoil,60+breath
    hx,hy = 15*interest-7*recoil,174-4*recoil
    left = (-71+sx+11*take,170+14*take)
    right = (74+31*recoil,170-33*recoil)
    arc = sin(take*pi)
    pose = Stance((sx,sy),(hx,hy),-4*interest-5*recoil,(left,right),
                  ((-102+sx+92*take-41*arc,273-140*take-20*arc),(99-57*recoil,273-68*recoil)),
                  18*sin(n*.12)-41*recoil)
    return 645-4*interest+27*recoil,193+breath+9*recoil,s,pose,interest,recoil,take


def sweet_contact(n):
    x,y,s,pose,*_ = sweet_pose(n)
    u,v = pose.wrists[0]
    return x+s*u,y+s*v


def courtyard(c,n):
    x,y,s,pose,interest,recoil,take = sweet_pose(n)
    with place(c,x,y,s):
        _actor(c,n,pose,tilt=-4*interest+3*recoil+take,yaw=-.2*interest-.13*recoil,
               gaze=-.9*interest-.54*recoil-.22*take,look=.63+.26*take,
               blink=key(n,(1764,0),(1766,1),(1769,0),(1785,0),(1786,1),(1789,0)),
               candy=n>=1785,smile=ease((n-1787)/10),mouth=1-take)


def basket_pose(n):
    lean = key(n,(1822,0),(1839,0),(1844,-1),(1853,-1),(1858,-.53),(1889,0),
               (1904,.15),(1910,1),(1916,1),(1926,.12),(1938,-.46),(1948,-1),
               (1964,-.48),(1986,.23),(2009,-.2))
    bow = key(n,(1899,0),(1910,1),(1916,1),(1927,0),(1943,.44),(1948,.69),
              (1962,.15),(1982,.36),(1995,.22))
    lift = key(n,(1838,0),(1844,1),(1852,1),(1856,0))
    size = key(n,(1821,.92),(1889,.88),(1902,.8),(1950,.74),(2009,.69))
    x = key(n,(1821,647),(1851,621),(1877,625),(1899,650),(1912,596),
            (1924,640),(1951,675),(1978,643),(2009,646))
    y = key(n,(1821,238),(1845,248),(1863,249),(1897,249),(1929,246),(1999,239))
    sx,sy = 15*lean,60-12*bow
    hx,hy = 42*lean,176-24*bow
    load = None
    if n>=1853:
        xoff = key(n,(1853,52),(1860,28),(1888,0),(1911,-7),(1929,11),(1949,10),(1979,3))
        height = key(n,(1853,112),(1861,120),(1901,128),(1910,109),(1926,131),(1980,112))
        load = xoff,height+3*sin(n*.34),11*lean+3*cos(n*.24)
        wrists = tuple(_support(load,i) for i in (-1,1))
    else:
        catch = ease((n-1849)/4)
        wrists = ((-95+54*lift+48*catch,275-139*lift+24*catch),
                  (95+17*lift,275-105*lift-33*catch))
    up = 1 if load else lift
    pose = Stance((sx,sy),(hx,hy),6*lean,
                  ((sx-72,171-26*up),(sx+78+17*up,170-26*up)),
                  wrists,48*lean+11*sin(n*.13))
    return x,y+bow*39+2*sin(n*.18),size,pose,lean,bow,lift,load


def procession(c,n):
    x,y,size,pose,lean,bow,lift,load = basket_pose(n)
    with place(c,x,y,size):
        _actor(c,n,pose,tilt=lean*14+bow*5,yaw=-.27*lean,gaze=-lean,
               look=.24+.65*bow,blink=key(n,(1852,0),(1854,1),(1857,0),(1903,0),
               (1905,1),(1908,0),(1936,0),(1938,1),(1942,0)),
               smile=.18+.52*bow,mouth=.9*abs(lean),load=load,stop=lift>.38)


def offered_basket(c,n,x,y,s):
    """Hand off one rim. Both sets of fingers reach the same drawing at frame 1853."""
    a,b,z,_,_,_,_,load = basket_pose(1853)
    u,v,angle = load
    t = ease((n-1836)/17)
    radius = s+(z-s)*t
    cx = (x-138*s)*(1-t)+(a+u*z)*t
    cy = (y+74*s)*(1-t)+(b+v*z)*t
    with place(c,cx,cy,radius,-18+(angle+18)*t):
        _hamper(c,n)
        with place(c,-63,32,.92,-27):
            _grip(c)
    # The foreground bearer releases with the near hand still under the lip.
    x0,y0 = x+91*s,y+64*s
    dx,dy = cx+53*radius-x0,cy+33*radius-y0
    with place(c,x0,y0,s):
        u,v = dx/s,dy/s
        shape(c,f"-43 -17 Q38 -32 43 31 Q4 {v+115} {u+15} {v+22} "
              f"L{u+14} {v-27} Q-79 {v+16} -43 -17",wash(0,0,0,83,W,0xD8D2D2),3)
        with place(c,u+20,v,1.46,11,True):
            _grip(c)


def ascending(c,n,x,y,scale):
    lift = ease((n-3161)/22)
    pose = Stance((0,60),(4,172),-4*lift,((-94,159),(96,157)),
                  ((-129-23*lift,248),(132+18*lift,243)),72*sin(n*.19))
    with place(c,x,y,scale):
        _actor(c,n,pose,glow=1,blink=1,wind=1)


def whisper(c,x,y,n,bow):
    """Both disguises keep the ear, bead and red lid in a broad comic profile."""
    with place(c,x,y,1,2*sin(n*.55),flip=bow):
        cloth = wash(-172,132,-34,319,0xBBC8C7,0x78898B,0x49575B)
        sash = 0xF2CCCA if bow else 0xCBCACD
        for i in range(6):
            h=27*i
            hair(c,(-36,-41,-193,-58+h,-84,202+h,-347,83+h),K,140,2)
            hair(c,(-24,-61,-173,-58+h,-127,264+h,-360,109+h),0x726A74,54,1,108)
        shape(c,"-69 49 Q-83 106 -157 98 Q-227 79 -358 367 L78 362 "
              "Q112 136 29 126 Q-6 141 14 49Z",cloth,6)
        shape(c,"-53 19 Q-94 95 -130 101 Q-75 115 -34 214 Q-19 136 43 143 "
              "L6 72Z",W,4)
        shape(c,"-135 95 Q-89 99 -37 194 L13 120 L48 130 L-56 328 Q-52 145 -135 95",
              0xD2D1D0,4)
        oval(c,-23,-74,188,134,K)
        for i in range(4):
            with place(c,flip=i%2==0):
                dy=i*28
                hair(c,(-34,-172,93,-256+dy,136,-57,211,-134+dy),K,80,2)
                hair(c,(-14,-179,66,-232+dy,146,-95,203,-128+dy),CLOUD,16,2,134)
        if bow:
            oval(c,-59,-189,82,72,K)
            hair(c,(-66,-190,-177,-251,-44,-351,-27,-221),K,59,2)
        shape(c,"-22 -127 Q49 -147 99 -107 Q108 10 154 34 L114 39 Q65 35 68 67 "
              "Q90 90 128 79 Q108 140 67 113 Q19 94 -24 140",SKIN,4)
        mark(c,"108 34 Q41 18 62 68 Q78 107 124 77 Q92 93 74 59 Q69 43 108 37",K)
        shape(c,"-41 48 Q-87 51 -122 -49 Q-78 -20 -48 -13",SKIN,2)
        hair(c,(-114,-39,-93,-18,-86,14,-57,17),K,5,2)
        oval(c,-69,54,13,14,RED)
        mark(c,"13 -31 Q51 3 89 -1 Q78 -24 13 -31",RED)
        mark(c,"13 -31 Q51 12 89 -1 Q48 18 13 -31 M48 30 Q93 54 104 33Z")
        hair(c,(16,-51,59,-67,84,-19,94,-35),K,11,2)
        hair(c,(-33,-98,-28,-4,-22,31,16,50),K,38,2)
        shape(c,"-193 -54 Q-115 -159 131 -109 L118 -48 Q-68 -105 -168 -9Z",sash,5)
        hair(c,(-183,-38,-124,-92,-35,-112,126,-80),INK,4,2,171)
        if bow:
            shape(c,"-25 -100 Q-102 -208 -148 -161 L-55 -92 Q-162 -118 -158 -13 "
                  "L-12 -85 Q17 -117 -25 -100Z",sash,5)
        with place(c,152,124+6*sin(n*.72),1,24):
            shape(c,"-23 13 Q-42 -12 -70 -17 Q-87 -36 -56 -33 L-32 -26 "
                  "L-52 -93 Q-51 -119 -36 -95 L-16 -40 L-15 -120 Q-4 -142 2 -119 "
                  "L1 -46 L27 -119 Q44 -126 44 -104 L21 -38 L59 -80 Q84 -89 74 -62 "
                  "L39 -17 L19 37 L18 128 L-35 128Z",SKIN,3)
            hair(c,(-22,-22,9,-20,24,-3,18,31),INK,2.6,1)
        shape(c,"-37 369 Q34 251 66 181 Q134 175 186 237 L165 438Z",cloth,5)
