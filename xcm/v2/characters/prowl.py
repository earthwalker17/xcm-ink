"""Silhouettes for the fall, rear, pounce and side-on roar."""

from math import sin
from xcm.engine.brush import place
from .strokes import GOLD, K, W, RED, hair, mark, shape, wash, bloom, oval

COAL = 0x37343B
SLATE = 0x50585B
FOAM = 0x95DFE2


def _curl(c,t,s,delay=0):
    """A folded mane with a gold edge and a broken ink fringe."""
    wave = sin(6*t+delay)
    with place(c,0,0,s,6*wave):
        paint = wash(-6,-77,49,48,0x27252B,0x5D5457,0x24232A)
        shape(c,"15 57 C-83 51 -62 -77 18 -76 C109 -79 104 -6 207 -62 "
              "C174 23 122 -17 119 47 Q83 12 57 43 Q41 65 15 57Z",paint,5)
        mark(c,"-27 32 C-57 -29 28 -68 50 -13 C64 25 15 38 8 12 "
             "Q5 -10 27 -4 C-6 11 42 28 40 -6 Q34 -36 1 -19 Q-24 -10 -27 32")
        hair(c,(5,-75,88,-105,99,32,216,-83+19*wave),K,15,2)
        hair(c,(-19,-28,68,-151,93,61,222,-111+22*wave),COAL,9,2)
        hair(c,(-42,-21,-14,-113,66,-84,94,-48),K,11,2)
        hair(c,(92,-53,161,6,183,-87,204,-113+22*wave),K,5,2)
        hair(c,(24,-70,95,-66,123,32,209,-62+19*wave),GOLD,4,2,148)
        hair(c,(18,54,90,33,95,-3,131,49),K,14,2)


def _paw(c,light):
    shape(c,"-41 -26 Q-12 -49 39 -20 Q57 1 55 39 Q50 57 31 53 "
          "Q19 64 -2 54 Q-13 63 -31 51 Q-54 59 -59 35 Q-59 3 -41 -26Z",light,5)
    for j in range(-2,2):
        with place(c,j*25+10,28,.95,-j*7):
            mark(c,"-15 23 Q-16 -23 5 -13 Q-9 -8 -10 22Z")
            shape(c,"-9 10 Q-7 26 6 41 L10 13 Q4 -3 -9 10Z",0x26212A,2)


def _leg(c,x,y,angle,fur,reach,back=False):
    with place(c,x,y,1,angle):
        u = 64*reach
        if back:
            shape(c,f"-81 -49 C-137 65 -26 104 -36 149 L-62 {206+u} "
                  f"L12 {217+u} Q19 164 62 121 C121 41 85 -46 26 -62",fur,6)
            hair(c,(-75,-29,-94,83,56,83,12,181),0xE7E2DF,26,2,120)
            paw = (-22,211+u)
        else:
            shape(c,f"-58 -37 Q-92 46 -51 116 Q-32 164 {-49+u} 248 "
                  f"L{39+u} 252 Q{31+u} 183 65 109 Q101 7 51 -33",fur,6)
            mark(c,"-47 12 Q24 40 24 97 C28 154 -45 134 -27 92 Q-17 72 3 87 "
                 "C-24 82 -30 122 -5 114 C41 95 -18 32 -47 12",GOLD,a=152)
            hair(c,(-51,5,-80,66,-5,148,u-46,242),K,10,2,150)
            paw = (u-8,246)
        with place(c,*paw,1,-angle*.31):
            _paw(c,fur)


def _fire(c,x,y,t):
    with place(c,x,y,.86,19*sin(t*6)):
        hair(c,(2,3,137,0,22,-99,148,-120),FOAM,48,2,188)
        hair(c,(1,3,86,-34,6,-69,46,-103),FOAM,26,2,188)
        hair(c,(51,-44,119,-17,89,-108,181,-89),FOAM,19,2,181)
        bloom(c,54,-35,79,FOAM,83)


def flank(c,t,stride,rear):
    """Work in the direction of travel. Lift the rib cage before the forepaws."""
    q=sin(t*8)
    haunch=-462-83*stride
    floor=145+169*rear
    coat=wash(-265,8,-267,291,0x323339,0x505C5F,0x8C9091)
    far=wash(-118,91,-174,372,K,0x51585A,0x7B7E80)
    hair(c,(haunch,floor,haunch-269,floor-148,haunch-175,420,haunch-418,239+71*q),K,28,2)
    _fire(c,haunch-421,236+71*q,t)
    _leg(c,haunch+57,floor+45,-16+35*q,far,.43,True)
    _leg(c,-80,151,-8-38*rear+12*q,far,.55)
    shape(c,f"-71 -36 Q-217 -14 {haunch+68} {floor-127} "
          f"C{haunch-99} {floor-204} {haunch-163} {floor+22} {haunch-36} {floor+77} "
          f"C{haunch+129} {floor+82} -267 302 -136 237 Q-62 208 -19 127Z",coat,7)
    hair(c,(haunch+16,floor+30,haunch+186,floor+70,-232,261,-134,214),W,62,2,73)
    _leg(c,haunch,floor+37,24+42*stride-26*q,coat,.61,True)
    _leg(c,-158,149,-14-37*rear-32*stride+18*q,coat,.36)
    for x,y in ((haunch+17,floor+39),(-267,119)):
        _fire(c,x,y,t+x*.09)


def rear_up(c,t,height):
    """An upright chest leaves space below the raised muzzle."""
    pulse=sin(t*7)
    with place(c,0,0,1,19):
        fur=wash(-61,138,-178,575,0x313237,SLATE,0x969192)
        shadow=wash(0,203,0,626,0x363039,0x726D73)
        hair(c,(-216,430,-511,286,-462,651,-637,387+49*pulse),K,26,2)
        _fire(c,-637,387+49*pulse,t)
        _leg(c,-117,425,9+8*pulse,shadow,.3,True)
        _leg(c,-17,245,-55+14*pulse,shadow,.09)
        shape(c,"-63 88 Q-17 196 -189 272 C-411 362 -310 532 -208 526 "
              "Q-105 510 2 385 C196 341 228 99 105 40Z",fur,7)
        hair(c,(-174,279,-221,332,-142,446,-219,492),W,37,2,77)
        _leg(c,-235,415,32+16*pulse,fur,.39,True)
        _leg(c,23,287,-49-18*height+8*pulse,fur,.52)
        _fire(c,-269,311,t)
        _fire(c,116,339,t+1)
        for j in range(3):
            with place(c,85-j*35,152+j*32,.8,42+j*16):
                _curl(c,t,.92,j)


def mane(c,t,side):
    """Follow the skull in the round, with the long locks swept towards the tail."""
    for i in (-1,1):
        with place(c,flip=i<0):
            for j,(x,y,angle,s) in enumerate(((76,-175,-83,1.04),(149,-146,-47,.99),
                                              (181,-73,-31,.89),(181,9,-9,.83),
                                              (144,88,26,.77),(87,147,61,.61))):
                with place(c,x,y,s*(1-i*side*.21),angle+6*sin(5*t+i*j)):
                    _curl(c,t,1,i*3+j)


def _teeth(c,count,y,upper,amount):
    for j in range(count):
        x=54+32*j
        length=(69 if j in (0,count-1) else 34+8*sin(j*5))*(.59+.41*amount)
        with place(c,x,y+j*2,1,0 if upper else 180):
            shape(c,f"-12 0 Q-8 {length*.55} 21 {length} Q9 16 18 -2",
                  wash(-11,0,0,length,0xA39D9D,W),2.5)


def profile(c,t,jaw):
    # Keep the far jaw dark. Rotate the lower teeth about the hinge below the eye.
    enamel=wash(-70,-72,108,148,0x484F55,0x73777D,0xB7B0AD)
    for j in range(7):
        with place(c,-126,-174+59*j,1,65-j*19,True):
            _curl(c,t,1.08+.21*sin(j*4),j)
    shape(c,"-119 -129 Q-28 -197 79 -109 L134 -49 L69 66 L-28 171 "
          "Q-146 96 -119 -129Z",enamel,6)
    bottom = 127+83*jaw
    shape(c,f"-75 23 Q19 -20 106 29 L168 53 C81 54 85 {bottom-22} 148 {bottom-24} "
          f"Q191 {bottom-13} 220 {bottom-39} Q238 {bottom+43} 145 {bottom+17} "
          f"Q114 {bottom-2} 62 {bottom} Q-40 {bottom-6} -75 23Z",enamel,5)
    mark(c,f"54 56 Q86 16 164 49 Q98 44 111 {bottom-54} Q55 {bottom-49} 54 56Z",K)
    mark(c,f"63 63 Q90 42 162 43 Q133 72 121 {bottom-32} "
         f"Q77 {bottom-39} 63 63",wash(69,56,113,bottom,0x627E89,0xB0D0D6))
    hair(c,(62,67,66,bottom-35,139,bottom-6,215,bottom-42),K,9,2)
    with place(c,235,bottom-32,.76,180):
        _teeth(c,4,0,True,jaw*.62)
    with place(c,0,0,1,-6*jaw):
        shape(c,"27 -16 Q108 -2 129 -28 Q172 -63 218 -49 Q257 -16 221 10 "
              "Q198 15 171 43 Q152 55 109 42 Q55 33 52 98",enamel,5)
        with place(c,53,13,.84,-5):
            _teeth(c,5,38,True,jaw)
        shape(c,"188 -44 Q251 -96 248 -51 Q246 -40 233 -20 Q226 -42 188 -44Z",K,4)
        mark(c,"212 -52 Q239 -70 236 -53 Q225 -41 222 -52 Q220 -43 212 -52",0xB3AEAF)
        hair(c,(49,74,67,-14,157,95,215,10),K,9,2)
    mark(c,"-44 -76 Q21 -32 114 -61 Q110 48 13 4 Q-29 -16 -44 -76")
    mark(c,"-8 -43 Q35 -7 94 -37 Q58 19 8 -13",RED)
    mark(c,"12 -34 Q41 -46 77 -33 Q79 11 12 -34",0xFFF7B0)
    bloom(c,57,-22,72,0xFFF188,106)
    mark(c,"86 -62 Q51 -100 22 -188 Q105 -122 101 -87Z",RED)
    shape(c,"-126 -60 Q-28 -155 87 -98 C139 -54 76 -1 27 -47 "
          "Q-29 -78 -78 -16Z",COAL,7)
    mark(c,"21 -51 C29 -88 98 -68 63 -51 Q37 -41 54 -60 Q51 -50 61 -56 "
         "C77 -83 25 -81 21 -51")
    shape(c,"-84 -113 C-118 -223 -184 -181 -220 -268 Q-162 -207 -79 -210 "
          "Q-10 -187 -39 -137",wash(-174,-200,-113,-102,W,0x908687),6)
    hair(c,(-52,-137,-81,-237,-148,-183,-215,-253),GOLD,7,2,144)
    shape(c,"-78 -71 Q-161 -43 -180 -102 C-211 -156 -290 -78 -308 -166 "
          "Q-245 -131 -194 -169 Q-113 -215 -78 -71",SLATE,7)
    mark(c,"-218 -141 C-106 -178 -179 -66 -196 -130 Q-188 -117 -173 -121 "
         "Q-160 -156 -218 -141")
    with place(c,-92,119,.76,5,True):
        _curl(c,t,1)
