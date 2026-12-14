"""Two distances in the pond. The camera wakes behind the lotus leaves."""
from math import sin

from xcm.engine.brush import key, place
from .strokes import K, W, hair, mark, oval, shape, wash

SLATE = 0x524D50
DUST = 0x938B8C
LINEN = 0xC7C3C4
EARTH = 0xB3A7A5


def _hat(c):
    weave=wash(-6,-122,-15,47,W,0x928F93,0xAAA5A7,0x6E696C)
    shape(c,"-127 -1 C-175 -95 -40 -136 8 -118 Q65 -117 108 -56 "
          "C187 -7 130 60 85 55 Q-63 62 -127 -1",weave,1.5,SLATE)
    hair(c,(-125,4,-182,-100,-14,-166,73,-82),K,4,2)
    hair(c,(109,-55,163,-6,143,33,108,48),K,4.5,2)
    hair(c,(-39,-119,22,-136,69,-111,104,-59),W,9,2)
    hair(c,(-119,1,-52,-85,5,-81,78,-46),SLATE,30,2,70)
    for j in range(5):
        x=-116+j*9
        hair(c,(x,-35+j*3,x+4,-19,x+9,-4,x+29,22),K,2.2,1,155)
    mark(c,"-113 -9 Q-94 -28 -68 -30 M-108 3 L-76 -18 M101 24 Q106 29 118 27 "
         "M94 33 L107 39",K,1.4,160)
    for x,y in [(-84,-99),(-76,-103),(-101,-83),(-105,-56),(-115,-40),(52,-97)]:
        oval(c,x,y,2,3,K,187)


def _face(c,n,near):
    _hat(c)
    mark(c,"-51 6 Q-79 -65 0 -61 Q68 -63 60 14 L43 40 L-51 14",K)
    face=wash(0,-64,6,91,EARTH,0x9E9190 if near else W,LINEN,EARTH)
    shape(c,"-47 -27 Q-46 -58 -5 -58 Q51 -60 45 -15 L49 7 Q63 -8 59 22 "
          "Q59 53 46 46 Q28 89 0 84 Q-31 79 -47 47 Q-58 57 -61 24 "
          "Q-63 -6 -51 8Z",face,2.7)
    hair(c,(-56,-17,-48,75,-31,82,3,84),K,7,2)
    hair(c,(46,0,49,45,36,69,21,74),K,4)
    hair(c,(-26,-40,-10,-43,14,-37,27,-42),SLATE,1.6)
    hair(c,(-12,-33,7,-38,12,-32,16,-35),SLATE,1)
    for j in (-1,1):
        with place(c,flip=j==1):
            hair(c,(-39,-8,-33,-29,-16,-25,-9,-20),K,9,2)
            hair(c,(-39,5,-22,-4,-17,-1,-11,1),K,4,2)
            hair(c,(-34,9,-24,0,-20,0,-15,2),SLATE,2)
            hair(c,(-28,17,-23,16,-17,12,-14,9),SLATE,1.6)
            hair(c,(-55,27,-62,9,-53,9,-51,17),SLATE,2)
    mark(c,"-8 -10 Q-4 -13 -4 -5 L-2 23 L-8 24",SLATE,1.7)
    shape(c,"-14 47 Q-4 32 14 47 Q-4 40 -14 47",W,1.3,SLATE)
    mark(c,"-27 73 Q-36 14 -10 23 Q-3 27 3 23 Q28 18 29 68 Q17 40 0 42 Q-25 39 -27 73",
         wash(0,22,0,62,K,SLATE,K))
    with place(c,0,64,1,4*sin(n*.24)):
        for j in range(9):
            x=(j-4)*2.25
            hair(c,(x,j%3*4,x+13,15,x,42,29+3*j,69-3*j),K if j%3 else SLATE,9,2,236)


def _sash(c):
    shape(c,"-69 300 Q-136 252 -100 326 Q-137 337 -112 366 Q-85 383 -58 337",
          wash(-110,295,-65,325,W,DUST,SLATE),4)
    hair(c,(-111,324,-100,318,-92,318,-66,321),K,4)
    shape(c,"-65 300 Q5 260 139 304 L144 327 C61 282 -32 353 -70 327Z",
          wash(-73,318,95,267,DUST,0x262427,K),4)
    hair(c,(-71,307,-43,312,-20,277,69,293),W,4,2,125)
    hair(c,(-83,334,-25,342,-31,311,56,316),K,6,2)


def _reach(c,n):
    # Draw the spread hand as a single contour. Thumb and sleeve both turn at the wrist.
    r=key(n,(1531,0),(1545,.65),(1555,1),(1567,.87),(1573,.84))
    with place(c,-107-5*r,129+7*r,.89+.11*r,-5+7*r):
        shape(c,"-48 -19 Q-24 -59 12 -23 L63 0 C36 58 -28 40 -48 -19",
              wash(-47,0,52,10,K,DUST,K),3)
        shape(c,"-34 7 Q-29 -18 -52 -32 Q-60 -47 -70 -35 Q-84 -27 -91 -35 "
              "L-77 -51 Q-103 -47 -102 -62 Q-101 -70 -69 -78 L-49 -79 "
              "C-118 -100 -98 -120 -69 -110 Q-39 -103 -17 -82 "
              "C-24 -104 -60 -138 -48 -149 Q-33 -159 -8 -121 Q10 -99 13 -76 "
              "Q17 -99 31 -97 Q39 -95 37 -83 Q38 -69 47 -63 "
              "Q55 -48 27 -25 L13 7 Q-1 14 -34 7Z",
              wash(-38,-139,-17,0,W,0xBFB7B7,0xA39798,0xBDB4B3),3.6)
        for v,w in [((-51,-146,-35,-149,-17,-123,-11,-94),7),
                    ((-88,-104,-75,-96,-56,-101,-33,-83),4),
                    ((-105,-60,-101,-45,-72,-74,-46,-56),6),
                    ((-89,-34,-75,-28,-72,-53,-52,-42),4),
                    ((22,-96,52,-103,19,-92,47,-61),7),
                    ((13,-76,12,-59,20,-57,28,-52),4),
                    ((-4,-18,14,-15,23,-11,40,-39),5)]:
            hair(c,v,K,w,2)
        hair(c,(-62,-39,-61,-30,-40,-37,-36,-21),SLATE,2)
        hair(c,(-96,-105,-77,-110,-55,-100,-36,-85),W,5,2)
        shape(c,"-44 -6 Q-32 19 19 10 L49 -14 L63 -2 C47 51 2 50 -45 19 "
              "Q-59 2 -44 -6Z",wash(-15,-3,36,22,0xAAA3A5,LINEN,DUST),3)
        hair(c,(-49,12,-17,33,14,53,44,25),K,6,2)


def stride(n,child=False):
    """Alternate the lifted sole while the other one carries the body."""
    return sin(.49*(n-1480)+.71) if child else sin(.4*(n-1480))


def farmer(c,x,y,s,n,near=False):
    swing=stride(n)
    with place(c,x,y,s):
        if near:
            shape(c,"-69 316 L-84 444 L175 443 L133 305",DUST,4)
        else:
            for side in (-1,1):
                lift=max(0,side*swing)
                with place(c,side*46,308,1,flip=side<0):
                    ankle=141-52*lift
                    reach=24+19*lift
                    shape(c,f"-37 -2 Q-49 41 {reach-30} {ankle} L{reach+24} {ankle+4} "
                          f"Q{107+31*lift} {71-25*lift} 26 -21Z",SLATE,5)
                    with place(c,reach,ankle,1,-29*lift):
                        shape(c,"-24 -12 Q16 -22 43 4 Q39 27 -28 14Z",K,3)
                        hair(c,(-18,10,4,8,20,14,37,6),W,4,1)
        coat=wash(2,82,110,315,DUST if near else W,LINEN if near else W,0xADA7A9)
        with place(c,61,95,1,0 if near else -11-16*swing):
            shape(c,"108 76 Q157 48 190 110 L202 134 Q199 148 188 140 "
                  "Q186 158 172 143 L158 136 Q134 137 125 110",EARTH,3)
            mark(c,"187 138 L183 128 M171 143 L163 133 M158 136 L151 126",SLATE,2)
            shape(c,"-38 2 C3 -55 74 15 133 53 Q145 58 136 69 Q159 70 148 87 "
                  "Q175 100 142 124 Q111 158 114 122 Q91 117 99 99 Q35 91 -6 92Z",coat,3)
            hair(c,(-2,-11,55,-22,61,26,133,52),K,5,2)
            hair(c,(13,85,42,80,61,68,83,44),SLATE,2)
            mark(c,"110 90 Q130 74 135 78 M117 108 Q135 102 143 91",SLATE,2)
        shape(c,"-107 192 C-167 195 -144 99 -105 74 Q-51 58 -27 65 "
              "L35 63 Q131 75 119 165 Q135 215 133 240 Q159 271 132 303 "
              "Q72 252 -56 307 Q-91 293 -66 249 L-69 175",coat,3)
        shape(c,"-34 49 Q-35 111 46 193 Q72 151 43 50",EARTH,2.5)
        hair(c,(-39,67,-65,132,110,209,98,286),K,5,2)
        hair(c,(-42,110,-38,142,-18,173,5,190),SLATE,3.4)
        hair(c,(56,109,78,159,67,183,64,219),SLATE,3)
        hair(c,(41,185,20,155,-8,144,-27,85),K,6,2)
        hair(c,(-65,262,-89,297,-59,308,-61,319),K,8,2)
        _sash(c)
        with place(c,0,sin(.17*n),1,1+sin(n*.14)):
            _face(c,n,near)
        if near:
            _reach(c,n)
        else:
            with place(c,-82,111,1,-24+11*swing):
                shape(c,"-45 23 Q-94 88 1 136 L53 106 Q3 36 11 6",W,5)
                shape(c,"-4 106 Q31 83 70 133 L35 151 L13 136Z",EARTH,4)


def child(c,x,y,s,n):
    with place(c,x,y,s):
        for side in (-1,1):
            lift=max(0,side*stride(n,True))
            with place(c,side*21,107,1,flip=side<0):
                foot=49-22*lift
                mark(c,f"-15 -5 L15 -4 L{14+16*lift} {foot} Q48 {foot+15} -12 {foot+7}Z")
        shape(c,"-45 42 L-29 16 L15 12 Q65 17 73 86 L45 81 L50 125 Q-1 136 -56 117 "
              "L-39 66 L-63 87 L-77 65Z",LINEN,4)
        mark(c,"-41 85 Q11 90 42 78 L43 96 L-51 97Z M-18 36 L2 63 L31 26 L-8 78Z")
        for j in range(6):
            with place(c,-68,86,1,60*j+3*n):
                shape(c,"0 0 Q-21 -22 0 -36 Q13 -29 0 0Z",0xF1D3D5,2)
        with place(c,angle=6*sin(n*.28)):
            oval(c,-55,-28,18,22,K)
            oval(c,55,-28,18,22,K)
            shape(c,"-46 7 C-69 -61 52 -67 47 1 Q54 40 4 40 Q-37 42 -46 7Z",W,4)
            mark(c,"-46 10 Q-64 -58 3 -46 Q56 -48 48 13 Q32 -11 17 -16 "
                 "L7 -7 L-2 -18 Q-9 -1 -21 -6 L-27 -12Z")
            for j in (-1,1):
                oval(c,j*17,7,4,6,K)
            mark(c,"-9 21 Q0 16 10 21 Q7 32 0 31 Q-9 29 -9 21")
