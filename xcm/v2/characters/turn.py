"""The held exposures between the last breath and the reverse of the head."""

from math import sin

from xcm.engine.brush import place, key
from .gesture import _prayer
from .village_head import View, portrait
from .strokes import K, W, hair, mark, wash, shape

BLACK = 0x07060B


def _wave(c, start, middle, tip, width, light, phase):
    # Two cubics with a common tangent. A heavier root splits into dry curved tips.
    x,y = start
    a,b,r,h = middle
    u,v,m,n = tip
    for j in range(10):
        p = (0,-.1,.16,-.21,.36,-.37,.44,-.47,.24,-.32)[j]
        w = width*(1,.65,.29,.18,.06,.04,.014,.02,.025,.011)[j]
        color = (BLACK,light,BLACK,0x9B939C,BLACK,BLACK,K,K,W,W)[j]
        alpha = (249,158,193,66,201,230,180,175,63,101)[j]
        d = width*p
        f = sin(phase+j*.63)
        q = 9*f if j else 0
        # Outline a ribbon with a blunt joint, then taper each tip separately.
        low,high = d-w*.39,d+w*.39
        spread = .94+.34*sin(phase+j*.2)
        dx = (v-n)*.004
        dy = (m-u)*.004
        mark(c,f"{x} {y+low} C{x+51} {y+low-43} {a-r} {b-h+low*spread} {a} {b+low} "
             f"C{a+r} {b+h+low} {u+q+low*dx} {v+low*dy} {m+q} {n+q} "
             f"C{u+q+high*dx} {v+high*dy} {a+r} {b+h+high} {a} {b+high} "
             f"C{a-r} {b-h+high*spread} {x+51} {y+high-43} {x} {y+high}Z",color,a=alpha)


    # Fine dry tails leave the main lock on slightly different tangents.
    for j in range(12):
        d = width * (.46-j*.078)
        wave = sin(phase+j*4)
        ink = K if j%4 else W
        hair(c,(a,b+d,a+r,b+h+d,u+11*wave,v+d*.56,m+18*wave,n+11*wave),
             ink,1.2+1.6*abs(wave),1,112 if j%4 else 62)
        hair(c,(x+7,y+d,x+55,y+d-34,a-r,b-h+d*1.47,a+4,b+d),
             ink,1.5+abs(wave),1,109 if j%4 else 60)


def _fan(c,n,turn):
    for side in (-1,1):
        drag = max(0,-turn*side)
        fold = max(0,turn*side)
        with place(c,flip=side<0):
            # The ends lag the skull for the first exposure, then fan out.
            lag = max(0,1-abs(turn-.43)/.32)
            c.scale(1+drag*.78-.55*fold+(.13 if side>0 else -.18)*lag,1)
            silk = wash(0,-20,53,232,BLACK,0x8D878F,0xCAC5CA)
            mark(c,"-6 -150 C154 -279 183 -71 257 34 Q300 128 290 315 L-8 359Z",silk)
            hair(c,(12,-8,217,-39,322,160,366,188),silk,125,2)
            hair(c,(52,-65,208,-1,345,-196,356,5),silk,115,2)
            hair(c,(31,17,281,35,284,112,318,275),silk,143,2)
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
                lift = drag*(103-19*i)+fold*(71-8*i)-12*lag
                if side<0:
                    if i==1:
                        u,v,m,k = 345,95,417,128
                    if i==2:
                        u,v,m,k = 357,77,384,24
                    if i==4:
                        u,v,m,k = 413,-92,369,44
                    if i<6:
                        m += (129+62*sin(i))*drag*drag
                        u += 96*drag*drag
                        v += 62*drag*sin(i*1.59)
                        k += 111*drag*sin(i*1.36)
                    else:
                        m -= drag*(61 if i==6 else 96)
                        u -= 34*drag
                        k += (52 if i==6 else 13)*drag
                        v += 52*drag
                if side>0 and i==1:
                    u,v,m,k = 364,234,406,99
                if side>0 and i==2:
                    u,v,m,k = 319,1,356,182
                _wave(c,(x,y),(a,b+flutter+lift*.58+(21 if i<2 else 0),r,h-24*drag),
                      (u,v+lift+18*sin(phase+1),m+flutter,k+lift+22*side*sin(phase)),
                      w*(.64 if i<2 else .96),0xB7B1B8 if i%3 else 0x77727B,phase)
            # Curl a few locks away from the common wind direction.
            hair(c,(99,-113,178,-47,308,-64,301,-171),K,46,2)
            hair(c,(131,-116,207,-52,289,-97,285,-139),0x726B72,19,2,182)
            hair(c,(125,-46,281,3,407,-110,437,21),K,21,2)
            hair(c,(128,32,243,123,268,249,362,116),K,24,2)
            for j in range(3):
                y=-93+j*37
                hair(c,(34,y,150,y-191,249,y+128,333,y-62+flutter),BLACK,24-j*5,2)
                hair(c,(39,y,118,y-161,260,y+115,334,y-56+flutter),0x86828C,7,2,124)
            hair(c,(17,-145,50,-253,121,-191,149,-188),BLACK,31,2)
            hair(c,(58,-174,106,-216,106,-188,177,-187),0x716C78,9,2,129)
            hair(c,(90,-78,214,74,410,-206,412,31),K,11,2)
            hair(c,(67,17,188,215,360,4,389,216),BLACK,21,2)
            if side<0:
                hair(c,(61,-146,181,-227,209,24,278,-163),K,38,2)
                hair(c,(39,-135,157,-201,209,-39,286,-157),0x7B757D,12,2,95)


def _shoulders(c,turn):
    plate = wash(0,107,19,268,W,0xCFD2D6,0xA5A7A9)
    skin = wash(52,73,41,238,0xF0DDDC,W,0xF5E6E2)
    with place(c,-24*turn,-11,1,turn*11):
        shape(c,f"-46 159 Q-43 141 {-41+72*turn} 43 L{42+48*turn} 47 "
              "Q36 148 46 159 L172 195 L138 371 L-152 386 L-159 169 Q-65 178 -46 159Z",plate,2)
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
        with place(c,14*yaw,-6*yaw):
            c.scale(1-.024*yaw,1+.03*yaw)
            _fan(c,n,yaw)
        if yaw:
            # Fill the shadow underneath the chin before the neck comes in front.
            shadow=wash(0,0,8,176,BLACK,0x45414A,0x968F96)
            mark(c,"-84 10 Q0 -7 126 7 C119 87 161 138 200 143 "
                 "Q164 117 142 113 C164 142 104 154 64 166 "
                 "L-36 161 Q-134 154 -168 182 Q-64 123 -84 10",shadow,a=191)
            for i in range(6):
                hair(c,(91+6*i,11,95,92,143,122+i*6,181+i*4,119+i*8),shadow,7,2,167)
        _shoulders(c,yaw)
        if yaw>.5:
            # Pass over the shoulder but leave the near ear in front.
            for i in range(3):
                with place(c,flip=True):
                    _wave(c,(69,14+i*8),(210,100+i*26,47,-9),
                          (324,37+i*66,382,183+i*79),54,0x837980,n*.19+i)
        with place(c,16*yaw**2,-12*yaw**3,1,14*yaw+11*yaw**4):
            angle = key(n,(2310,0),(2311,22),(2314,25),(2315,38),(2318,43),(2319,78))
            portrait(c,n/30,View(angle,3),angle-13*yaw,blink=1,gaze=0,look=0,
                     smile=0,mouth=0,wound=False,surprise=0,prayer=True)
            for i in range(8):
                v=sin(i*2.5)
                hair(c,(57*yaw-7,-151+i,-3,-220+41*v,-133,-113+29*v,-149,-74+9*i),
                     0x88848C if i%2 else K,6+i*2,2,84)
            if yaw:
                hair(c,(57*yaw,-146,121,-163,181,-46,141,15),K,11,2)
                hair(c,(57*yaw,-144,96,-153,172,-33,125,27),0x7A7781,9,2,134)
                hair(c,(-48+45*yaw,-112,-14,-172,82,-107,51,-182),K,8,2)
        with place(c,78*yaw**1.8,259+39*yaw,1,15*yaw):
            for side in (-1,1):
                with place(c,flip=side<0):
                    c.scale(1+.5*side*yaw,1)
                    _prayer(c,0xFFF9F7)
                    mark(c,"0 8 L31 6 L55 93 L0 112Z",K)
