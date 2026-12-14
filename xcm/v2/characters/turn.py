"""The held exposures between the last breath and the reverse of the head."""

from math import sin

from xcm.engine.brush import place, key
from .gesture import _prayer
from .portrait import face
from .strokes import K, W, hair, mark, wash, shape

BLACK = 0x07060B


def _wave(c, start, middle, tip, width, light, phase):
    # Two cubics with a common tangent. A heavier root splits into dry curved tips.
    x,y = start
    a,b,r,h = middle
    u,v,m,n = tip
    for j in range(10):
        p = (0,-.1,.16,-.21,.36,-.37,.44,-.47,.24,-.32)[j]
        w = width*(1.1,.62,.36,.18,.06,.04,.014,.02,.025,.011)[j]
        color = (BLACK,light,BLACK,0x9B939C,BLACK,BLACK,K,K,W,W)[j]
        alpha = (251,178,213,78,222,239,209,193,69,110)[j]
        d = width*p
        f = sin(phase+j*.63)
        q = 9*f if j else 0
        # Outline a ribbon with a blunt joint, then taper each tip separately.
        low,high = d-w*.39,d+w*.39
        spread = 1+.32*sin(phase+j*.2)
        dx = (v-n)*.008
        dy = (m-u)*.008
        mark(c,f"{x} {y+low} C{x+51} {y+low-43} {a-r} {b-h+low*spread} {a} {b+low} "
             f"C{a+r} {b+h+low} {u+q+low*dx} {v+low*dy} {m+q} {n+q} "
             f"C{u+q+high*dx} {v+high*dy} {a+r} {b+h+high} {a} {b+high} "
             f"C{a-r} {b-h+high*spread} {x+51} {y+high-43} {x} {y+high}Z",color,a=alpha)


def _fan(c,n,turn):
    for side in (-1,1):
        drag = max(0,-turn*side)
        fold = max(0,turn*side)
        with place(c,flip=side<0):
            c.scale(1+drag*.66-.55*fold,1)
            silk = wash(0,-20,53,281,BLACK,0x68616A,0xB7B1BA)
            mark(c,"-6 -150 C154 -279 183 -71 257 34 Q300 128 290 315 L-8 359Z",silk)
            hair(c,(12,-8,217,-39,322,160,366,188),silk,242,2)
            hair(c,(68,-83,194,64,271,-81,389,41),BLACK,119,2)
            for i,(x,y,a,b,r,h,u,v,m,k,w) in enumerate((
                    (31,73,249,192,58,-13,375,143,362,256,79),
                    (45,29,224,120,54,18,338,151,353,74,66),
                    (58,-27,239,49,79,32,382,15,363,161,99),
                    (10,-145,177,-101,69,25,311,-163,367,-127,79),
                    (29,-88,274,-47,75,-27,463,-106,393,64,109),
                    (41,-64,254,-17,69,-12,351,-44,373,-6,57),
                    (5,-181,125,-175,55,39,221,-220,277,-175,55),
                    (0,-165,79,-197,41,11,174,-152,179,-231,39))):
                phase = n*.21+i*3.7+side
                flutter = 12*sin(phase)
                lift = drag*(103-19*i)+fold*(71-8*i)
                if i in (1,4) and side<0:
                    u,v,m,k = (414,148,382,63) if i==1 else (458,-112,364,32)
                if i==2 and side<0:
                    u,v,m,k = 409,59,355,173
                _wave(c,(x,y),(a,b+flutter+lift*.58,r,h-24*drag),
                      (u,v+lift+18*sin(phase+1),m+flutter,k+lift+22*side*sin(phase)),
                      w,0x64606A if i%3 else 0x49464F,phase)
            for j in range(3):
                y=-93+j*37
                hair(c,(34,y,150,y-191,249,y+128,333,y-62+flutter),BLACK,24-j*5,2)
                hair(c,(39,y,118,y-161,260,y+115,334,y-56+flutter),0x86828C,7,2,124)
            hair(c,(17,-145,50,-253,121,-191,149,-188),BLACK,31,2)
            hair(c,(58,-174,106,-216,106,-188,177,-187),0x716C78,9,2,129)
            hair(c,(90,-78,214,74,410,-206,412,31),K,11,2)
            hair(c,(67,17,188,215,360,4,389,216),BLACK,21,2)


def _shoulders(c,turn):
    plate = wash(0,107,19,268,W,0xCFD2D6,0xA5A7A9)
    skin = wash(52,73,41,238,0xF0DDDC,W,0xF5E6E2)
    with place(c,-28*turn,-12,1,turn*11):
        shape(c,f"-39 178 Q-38 141 {-41+72*turn} 43 L{42+83*turn} 47 "
              "Q36 148 57 169 L172 195 L138 371 L-152 386 L-159 169 Q-65 178 -39 178Z",plate,2)
        for side in (1,-1):
            with place(c,flip=side<0):
                c.scale(1-turn*(.62 if side>0 else .17),1)
                mark(c,"0 184 Q0 155 41 132 L49 154 Q38 180 0 184",0x6D686E)
                shape(c,"129 219 Q184 138 224 191 C261 224 302 213 374 280 "
                      "L304 372 L123 312Z",skin,3)
                shape(c,"51 154 Q123 185 201 117 Q215 136 193 176 "
                      "Q163 167 143 222 Q124 255 61 249",plate,2,0x665D63)
                hair(c,(201,117,139,145,171,234,69,249),K,11,2)
                hair(c,(199,118,231,121,185,218,193,176),K,5,1)
                hair(c,(58,163,61,196,31,237,16,248),K,2.6,1)
                mark(c,"136 157 Q104 177 119 193 Q131 201 87 233 Q119 204 114 197 "
                     "Q98 171 136 157",0x827E83)
                shape(c,"31 230 C51 304 163 192 261 261 L311 340 L29 341Z",
                      wash(121,249,119,310,0x302A32,BLACK),3)
                hair(c,(181,234,206,237,214,256,228,273),W,4,2)


def prayer_turn(c,n):
    """The clasp travels a shorter arc than the forehead, with a late wrist roll."""
    yaw = key(n,(2310,0),(2311,.43),(2314,.43),(2315,.7),(2318,.7),(2319,1))
    x = key(n,(2310,636),(2311,640),(2314,640),(2315,681),(2318,681),(2319,729))
    y = key(n,(2310,272),(2311,282),(2314,282),(2315,296),(2318,296),(2319,314))
    with place(c,x,y):
        _fan(c,n,yaw)
        _shoulders(c,yaw)
        with place(c,0,0,1,20*yaw):
            face(c,n/30,yaw=yaw,blink=1,wind=.38,pitch=.75)
        if yaw>.5:
            # The near tresses now sweep in front of the lifted shoulder.
            for i in range(3):
                with place(c,flip=True):
                    _wave(c,(71,32+i*17),(209,125+i*43,72,20),
                          (356,99+i*34,419,258+i*32),44,0x837980,n*.19+i)
        with place(c,85*yaw**1.6,260+47*yaw,1,16*yaw):
            for side in (-1,1):
                with place(c,flip=side<0):
                    c.scale(1+.5*side*yaw,1)
                    _prayer(c,0xFFF9F7)
                    hair(c,(23,-64,23,-48,19,-19,20,4),K,2.4,1)
                    mark(c,"0 8 L42 6 L55 93 L0 112Z",K)
