"""The held exposures between the last breath and the reverse of the head."""

from math import sin

from xcm.engine.brush import place, key
from .gesture import _prayer
from .village_head import View, portrait
from .silk import lock
from .strokes import K, W, hair, mark, wash, shape

BLACK = 0x07060B


def _wave(c, start, middle, tip, width, light, phase):
    x,y = start
    a,b,r,h = middle
    lock(c,(x,y,x+51,y-43,a-r,b-h,a,b,a+r,b+h,*tip),width,phase,.78,light=light)


# Guide points in the plane of the shoulders. The left curls lengthen into
# the wind. The far locks trail behind the chin instead of shrinking in place.
_FAN = (
    (54,62,119,221,221,136,300,151,373,166,359,240,521,188,68),
    (99,54,202,133,318,114,378,134,451,163,426,223,404,227,84),
    (63,-39,123,51,211,122,295,92,369,71,420,116,467,9,102),
    (59,-52,154,-2,206,44,280,15,339,-8,378,-63,416,24,83),
    (64,-113,164,-26,231,-28,319,-68,419,-114,507,-25,413,9,99),
    (48,-117,166,-89,188,-138,273,-143,356,-148,454,-59,487,-134,38),
    (11,-158,105,-210,130,-102,211,-146,304,-196,348,-236,417,-159,87),
    (7,-192,79,-272,136,-163,184,-175,232,-187,242,-229,196,-245,37),
    (16,-148,110,-215,169,-127,248,-126,307,-123,360,-198,371,-205,57),
)
_SWEEP = (
    (54,4,151,185,288,100,371,150,518,207,485,314,637,278),
    (55,-42,162,215,264,114,378,109,570,101,639,166,793,315),
    (29,-111,105,49,242,56,339,42,544,13,638,109,790,21),
    (28,-117,181,82,217,114,353,116,568,115,757,27,823,178),
    (44,-142,243,70,316,70,475,16,647,-42,704,-95,774,21),
    (78,-97,173,1,325,6,429,-4,559,-14,654,-72,718,-46),
    (11,-160,85,-237,234,5,409,-55,571,-110,628,-229,824,-108),
    (81,-174,111,-201,192,-176,194,-208,198,-238,153,-253,138,-243),
    (14,-154,106,-221,237,-85,333,-85,435,-85,553,-224,438,-165),
)
_FOLD = (
    (41,69,87,138,62,206,89,249,141,331,98,363,33,372),
    (31,74,105,137,27,204,82,260,130,310,94,351,54,343),
    (45,10,110,90,16,152,84,168,135,180,151,144,129,116),
    (38,-87,119,-20,41,68,84,123,124,172,157,145,178,125),
    (45,-112,126,-86,167,-68,154,-9,149,18,124,42,113,99),
    (54,-98,112,-20,147,-63,187,-44,211,-33,211,6,177,48),
    (26,-131,74,-168,117,-161,148,-129,181,-94,177,-75,152,-42),
    (14,-140,65,-135,147,-146,139,-198,131,-253,95,-245,96,-271),
    (32,-138,56,-142,111,-97,145,-94,167,-91,193,-57,173,-33),
)


def _stream(n, side, index, turn):
    """Lead with the root. Give the outside bend and the dry tip a later onset."""
    source = _FAN[index]
    target = _SWEEP[index] if side<0 else _FOLD[index]
    phase = n*.158+index*3.7+side
    wake = sin(phase)
    tip_lag = key(n,(2310,0),(2312,.16),(2315,.53),(2318,.74),(2321,1))
    if side<0:
        tip_lag = key(n,(2310,0),(2312,.21),(2314,.32),(2316,.64),(2319,.93),(2321,1))
    arc = []
    for i in range(7):
        r = i/6
        f = turn+(tip_lag-turn)*r*r
        x, y = source[i*2:i*2+2]
        u, v = target[i*2:i*2+2]
        if side>0:
            # A deeper bend on the far side leaves paper around the earring.
            y += r*(49*sin(index*3.3)-23)
            x += r*(45*sin(index*4.2)-13)
            if index==7 and i>=4:
                y += (35,138,117)[i-4]
                x += (48,123,69)[i-4]
        arc.extend((x+(u-x)*f+r*11*wake,
                    y+(v-y)*f+r*14*sin(phase-r*1.7)+24*f*(1-f)*sin(index*2.6)))
    return arc


def _fan(c,n,turn):
    for side in (-1,1):
        with place(c,flip=side<0):
            fold = max(0,turn*side)
            drag = max(0,-turn*side)
            silk = wash(0,-112,45,229,BLACK,0x393539,0xB6AFB3)
            with place(c):
                c.scale(1+drag*.29-fold*.63,1)
                mark(c,"-6 -163 C145 -218 146 -133 229 12 Q303 84 228 326 L-8 352Z",silk)
                hair(c,(19,-2,190,17,196,163,431,117),silk,189,2)
                hair(c,(27,-68,160,22,314,-86,396,22),silk,147,2)
                hair(c,(47,49,145,161,258,138,322,319),silk,119,2)
            for i,guide in enumerate(_FAN):
                arc = _stream(n,side,i,turn)
                width = guide[-1]*(.93-.52*fold+.04*drag)
                light = (.69,.77,.9,.52,.84,.42,.76,.89,.29)[i]
                lock(c,arc,width,i*8.15+side*.72+sin(n*.13)*.25,light,
                     loose=1.16 if i<4 else .92)
                if i in (1,4,6) and side<0:
                    a,b,u,v,m,k,x,y = arc[6:]
                    lift = sin(n*.22+i)*12
                    # Hooks split off the last bend, leaving a thin gap of paper.
                    d = -1 if i==6 else 1
                    hair(c,(a,b,u+53,v-69*d,m+49,k-24,x+23,y+72*d+lift),K,9,2)
                    hair(c,(a,b-6,u+53,v-72*d,m+74,k-39,x+32,y+51*d+lift),K,4,2)
                    hair(c,(a,b+3,u-26,v+72*d,m-49,k+21,x+32,y+34*d+lift),K,7,1)
            # Stray ends escape on the far side of the arch.
            if side<0:
                lock(c,(13,-73,212,7,200,196,441+319*drag,63),37,6,.57)
                lock(c,(75,-153,174,-87,304,-64,303+168*drag,-153),29,9,.56)
            else:
                lock(c,(28,-15,135,126,384-229*fold,196,439-312*fold,97),59,3,.51)
                lock(c,(32,-177,156,-93,241-79*fold,-46,331-149*fold,-181),43,7,.46)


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
