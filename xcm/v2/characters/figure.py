"""Nian from the sickbed to the valley. Distances are in the standing drawing."""

from dataclasses import dataclass
from math import atan2, cos, degrees, hypot, pi, radians, sin

from xcm.engine.brush import place, key, ease
from .parcels import stack
from .nian import _locks
from .portrait import face
from .village_head import View, mane, portrait
from .strokes import K, W, hair, mark, shape, oval, wash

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


def _segment(c,a,b,upper,wrap=False,braced=False):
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
        if braced:
            # The elbow faces the viewer during the take. Shorten the seam as
            # the forearm foreshortens, keeping a rounded cap under the wrap.
            cap = min(17, .26*length)
            shape(c,f"-12 0 C-12 -14 11 -16 12 0 Q14 {u} 8 {length+4} "
                  f"L-8 {length+4} Q-15 {u} -12 0Z",cuff,1.55)
            hair(c,(-11,1,-6,3,-1,cap,1,cap+1),0x887D83,3.1,1)
            hair(c,(11,1,6,3,3,cap,0,cap+1),K,2.6,2)
            hair(c,(-9,0,-11,u,-6,length*.9,-8,length),W,2.4,2,129)
            hair(c,(-8,length-3,-2,length,6,length-4,9,length-7),W,1.8,1,168)
            return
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


def _candy(c,n):
    with place(c,0,0,1,key(n,(1785,5),(1793,18),(1804,13))):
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
    stack(c, n)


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
           wound=False,load=None,candy=False,stop=False,glow=0,wind=0,
           pitch=0,lag=0,surprise=0):
    t=n/30
    with place(c,0,0,.356,tilt):
        if glow:
            _locks(c,t,wind,glow,True,yaw)
        else:
            mane(c,t,yaw,lag,wound)
    if not wound:
        _skirt(c,pose)
    for side,elbow in zip((-1,1),pose.elbows):
        _segment(c,pose.socket(side),elbow,True,side<0)
    if not glow:
        # Join the nape under the ear to the collar, even in full profile.
        turn = sin(radians(yaw))
        pivot = 9*turn
        sx,sy = pose.shoulder
        skin = wash(0,14,0,sy,0x766E78,0xD6C8C9,W)
        shape(c,f"{pivot-13} 3 Q{pivot-12} {sy*.72} {sx-16} {sy+1} "
              f"L{sx+16} {sy+1} Q{pivot+14} {sy*.71} {pivot+13} 4Z",skin,1.2)
    _bodice(c,pose,wound)
    if not glow:
        mark(c,f"{pivot-12} 3 Q{pivot-11} {sy*.72} {sx-15} {sy-1} "
             f"Q{sx} {sy+3} {sx+14} {sy-2} Q{pivot+13} {sy*.71} {pivot+12} 4Z",skin)
    with place(c,0,0,.356,tilt):
        if glow:
            _locks(c,t,wind,glow,turn=yaw)
            face(c,t,blink=blink,gaze=gaze,look=look,glow=glow,scars=wound,
                 smile=smile,mouth=mouth,wind=wind,yaw=yaw,pitch=.6*look)
        else:
            portrait(c,t,View(yaw,pitch),lag,blink,gaze,look,smile,mouth,wound,surprise)
    for i,(elbow,wrist) in enumerate(zip(pose.elbows,pose.wrists)):
        _segment(c,elbow,wrist,False,wound,braced=not (glow or wound))
        if load:
            continue
        with place(c,*wrist):
            if i==0 and candy:
                _candy(c,n)
            elif i==0 and stop:
                with place(c,0,0,1,12*ease((n-1833)/6)+37*ease((n-1847)/6)):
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


def _wake_turn(n):
    return key(n,(1598,-12),(1620,-9),(1626,-14),(1633,-26),
               (1642,-68),(1652,-80),(1656,-79),(1666,-23),(1689,-8),(1718,0))


def waking(c,n):
    # The eyes seek the window first. The shoulders catch up to the neck.
    twist = -sin(radians(_wake_turn(n-3)))
    lift = ease((n-1598)/36)
    rise = ease((n-1660)/59)
    x = key(n,(1598,941),(1620,927),(1642,818),(1654,801),(1672,753),(1718,742))
    y = key(n,(1598,398),(1624,357),(1644,293),(1668,294),(1718,279))
    sx = 2+14*twist
    sy = 24+22*lift+1.8*sin(n*.13)
    left = (-53-19*twist-11*rise,119+25*lift)
    right = (90+17*twist,113+38*lift)
    pose = Stance((sx,sy),(4+49*twist,sy+134),5-13*twist,
                  (left,right),((-34+49*lift,212),(151-14*lift,242)))
    with place(c,x,y,1.52-.05*lift-.35*rise):
        _actor(c,n,pose,wound=True,yaw=_wake_turn(n),lag=_wake_turn(n-4),
               tilt=key(n,(1598,9),(1617,0),(1633,-8),(1646,-3),(1654,-2),(1667,-8),(1693,-3)),
               pitch=key(n,(1598,16),(1628,9),(1645,5),(1653,0),(1666,9),(1696,4)),
               blink=key(n,(1621,1),(1628,0),(1646,0),(1651,1),(1654,1),(1659,0)),
               gaze=key(n,(1620,-.23),(1632,-.85),(1645,-.61),(1657,-.5),(1668,.18),(1692,.41)),
               look=key(n,(1620,.69),(1636,.29),(1657,.05),(1684,.08)),
               mouth=key(n,(1617,0),(1628,.34),(1645,0),(1676,.3)))


def sweet_pose(n):
    recoil = key(n,(1765,0),(1773,1),(1783,1),(1791,0))
    take = ease((n-1778)/15)
    interest = key(n,(1734,0),(1747,1),(1765,1),(1772,.07),(1787,0))
    s = key(n,(1719,1.06),(1747,1),(1819,.92))
    breath = 2*sin(n*.17)
    sx,sy = 8*interest-6*recoil,60+breath-3*recoil
    hx,hy = 16*interest-11*recoil,174-4*recoil
    left = (-71+sx+11*take,170+14*take+8*sin(take*pi))
    right = (74+31*recoil,170-33*recoil)
    arc = sin(take*pi)
    pose = Stance((sx,sy),(hx,hy),-4*interest-5*recoil,(left,right),
                  ((-102+sx+92*take-41*arc,273-140*take-20*arc),(99-57*recoil,273-68*recoil)),
                  18*sin(n*.12)-41*recoil)
    return 645-5*interest+24*recoil,197+breath+7*recoil,s,pose,interest,recoil,take


def sweet_contact(n):
    x,y,s,pose,*_ = sweet_pose(n)
    u,v = pose.wrists[0]
    return x+s*u,y+s*v


def _sweet_turn(n):
    return key(n,(1728,0),(1746,-18),(1764,-15),(1773,-22),(1783,-17),(1793,3),(1819,0))


def courtyard(c,n):
    x,y,s,pose,interest,recoil,take = sweet_pose(n)
    with place(c,x,y,s):
        _actor(c,n,pose,tilt=-2*interest+2*recoil+take,yaw=_sweet_turn(n),lag=_sweet_turn(n-4),
               pitch=4+6*interest+5*take, surprise=.78*recoil,
               gaze=key(n,(1729,0),(1739,-.82),(1766,-.74),(1776,-.41),(1784,-.38),
                        (1790,.23),(1799,0)),look=.21+.31*interest+.55*recoil+.63*take,
               blink=key(n,(1765,0),(1767,.61),(1770,0),(1785,0),(1787,.84),(1790,0)),
               candy=n>=1785,smile=ease((n-1787)/10),mouth=(.36+.43*recoil)*(1-take))


def _basket_weight(n):
    # Give way at the hips, with a small counterturn over the near shoulder.
    lean = key(n,(1822,0),(1834,0),(1842,-.42),(1848,-.38),(1856,-.12),(1889,0),
               (1904,.15),(1910,.77),(1916,.75),(1926,.12),(1938,-.38),(1948,-.69),
               (1964,-.36),(1986,.23),(2009,-.2))
    bow = key(n,(1899,0),(1910,1),(1916,1),(1927,0),(1943,.44),(1948,.69),
              (1962,.15),(1982,.36),(1995,.22))
    xoff = key(n,(1853,42),(1861,35),(1881,29),(1897,0),(1911,-7),(1929,11),(1949,10),(1979,3))
    height = key(n,(1853,121),(1861,125),(1901,128),(1910,109),(1926,131),(1980,112))
    angle = key(n,(1853,-13),(1861,-9),(1881,-12),(1895,0))
    load = xoff,height+3*sin(n*.34),angle+8*lean+1.3*cos(n*.24)
    return lean,bow,load


def basket_pose(n):
    lean,bow,rim = _basket_weight(n)
    lift = key(n,(1833,0),(1840,1),(1850,1),(1856,0))
    size = key(n,(1821,.92),(1889,.88),(1902,.8),(1950,.74),(2009,.69))
    x = key(n,(1821,647),(1828,643),(1842,610),(1848,611),(1856,615),(1883,620),(1899,650),(1912,619),
            (1924,640),(1951,675),(1978,643),(2009,646))
    y = key(n,(1821,238),(1836,238),(1842,241),(1850,240),(1857,253),(1880,252),(1897,249),(1929,246),(1999,239))
    sx,sy = 6*lean,57-8*bow
    hx,hy = 28*lean,176-24*bow
    catch = ease((n-1847)/6)
    load = None
    if n>=1853:
        load = rim
        wrists = tuple(_support(load,i) for i in (-1,1))
    else:
        rest = ((-95+50*lift+10*sin(pi*lift),275-146*lift),(95+14*lift,275-111*lift))
        contact = _basket_weight(1853)[2]
        rim = tuple(_support(contact,i) for i in (-1,1))
        wrists = tuple((u+(a-u)*catch,v+(b-v)*catch)
                       for (u,v),(a,b) in zip(rest,rim))
    up = lift+(1-lift)*catch
    pose = Stance((sx,sy),(hx,hy),6*lean,
                  ((sx-72-6*(up-catch),171-15*up-3*catch),(sx+78+5*up,170-28*up)),
                  wrists,48*lean+11*sin(n*.13))
    return x,y+bow*39+2*sin(n*.18),size,pose,lean,bow,lift,load


def _basket_turn(n):
    return key(n,(1832,0),(1841,15),(1847,14),(1856,7),(1882,6),(1892,-8),
               (1906,-25),(1915,-21),(1930,1),(1945,16),(1964,9),(1979,-12),(1997,6))


def procession(c,n):
    x,y,size,pose,lean,bow,lift,load = basket_pose(n)
    with place(c,x,y,size):
        _actor(c,n,pose,tilt=key(n,(1834,0),(1843,2),(1856,4),(1881,2),(1896,-3),
               (1911,4),(1930,0),(1947,10),(1964,1),(1984,-1)),yaw=_basket_turn(n),
               lag=_basket_turn(n-4),pitch=key(n,(1833,1),(1840,5),(1849,5),(1857,13),
               (1888,10),(1902,5),(1912,15),(1928,3),(1948,11),(1967,4)),
               gaze=key(n,(1829,0),(1836,.79),(1844,.41),(1854,.03),(1888,.08),
                        (1904,-.62),(1928,.14),(1942,.58),(1968,-.17),(1987,-.45)),
               look=key(n,(1831,-.14),(1839,.34),(1847,.36),(1855,.86),(1883,.81),
                        (1898,.27),(1913,.84),(1927,.28),(1948,.84),(1965,.36)),
               surprise=key(n,(1833,0),(1840,.93),(1851,.82),(1857,.46),(1888,.4)),
               blink=key(n,(1858,0),(1860,1),(1863,0),(1903,0),(1905,1),(1908,0),
                         (1936,0),(1938,1),(1942,0)),
               smile=key(n,(1833,.69),(1839,0),(1887,0),(1900,.63),(1934,.44),(1946,.12)),
               mouth=key(n,(1833,0),(1841,.89),(1852,.71),(1857,.54),(1883,.37),(1894,.1)),
               load=load,stop=lift>.38)


def ascending(c,n,x,y,scale):
    lift = ease((n-3161)/22)
    pose = Stance((0,60),(4,172),-4*lift,((-94,159),(96,157)),
                  ((-129-23*lift,248),(132+18*lift,243)),72*sin(n*.19))
    with place(c,x,y,scale):
        _actor(c,n,pose,glow=1,blink=1,wind=1)
