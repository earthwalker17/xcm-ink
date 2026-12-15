"""Nian's head, from the crouch to the bared teeth and the open roar."""

from math import sin

from xcm.engine.brush import place
from .strokes import K, W, RED, hair, mark, shape, wash, bloom, oval

DUSK = 0x2B272D
BRASS = 0xC0A471
AMBER = 0xFFF8BF
SLATE = 0x555F63


def _curl(c, t, phase, lift=0):
    """Paint from the curl outwards. Only the separated tips catch the gust."""
    wave = sin(5*t+phase)
    end = -56+22*wave-61*lift
    length = 199+24*sin(phase*1.7)+48*lift
    paint = wash(-6,-77,49,48,0x27252B,0x585257,0x24232A)
    shape(c,f"18 58 C-90 52 -63 -84 18 -76 C95 -73 107 22 {length} {end} "
          "C154 31 113 3 90 18 Q65 56 18 58",paint,4)
    mark(c,"-38 36 C-88 -41 33 -101 54 -24 C67 23 10 39 5 8 "
         "Q0 -21 33 -10 C-1 -11 36 37 43 -4 C44 -44 -38 -48 -38 36")
    hair(c,(-48,-16,-23,-119,75,-68,91,-44),K,23,2)
    hair(c,(-52,5,-74,-83,39,-104,94,-43),DUSK,6,2)
    hair(c,(17,-71,94,-81,105,31,length+10,end-12),K,28,2)
    hair(c,(18,56,103,49,59,-10,151,4),K,20,2)
    hair(c,(72,26,98,-8,156,40,length,end-20),K,11,2)
    hair(c,(32,-74,120,-82,92,40,length+17,end-47),K,5,2)
    hair(c,(75,-47,134,2,length-41,-42,length-16,end-55),K,4,2,176)
    if sin(phase) > -.28:
        hair(c,(39,-63,99,-62,115,35,length-7,end+4),BRASS,9,2,189)
    else:
        hair(c,(17,-39,51,-22,32,46,92,25),0x8F7C72,7,1,101)


def mane(c,t,side,lift=0):
    """Fan the locks over the nape. Pitch on the longer roots trails the brow."""
    oval(c,0,-12,216,222,K)
    for i in (-1,1):
        with place(c,flip=i<0):
            for j,(x,y,angle,s) in enumerate(((42,-160,-94,1.26),(120,-152,-60,1.09),
                                              (162,-123,-30,1),(194,-38,-2,1.04),
                                              (181,19,24,.93),(135,82,44,.83),
                                              (87,146,72,.74),(29,166,107,.69))):
                phase=i*2+j*1.7
                pitch=angle+7*sin(phase)+4*sin(5*t+phase)-34*lift*(1-j/8)
                with place(c,x,y,s*(1-i*side*.23),pitch):
                    _curl(c,t,phase,lift)


def _horn(c):
    shape(c,"42 -154 C34 -248 176 -218 167 -312 C208 -264 166 -227 122 -211 "
          "C86 -192 109 -143 68 -132 Q47 -132 42 -154Z",
          wash(53,-131,105,-237,0xA69EA0,0xF4EBDF,W,0xB7ADAB),5)
    hair(c,(83,-136,100,-245,182,-193,175,-286),K,12,2)
    hair(c,(49,-144,29,-241,165,-214,169,-287),AMBER,7,2)
    hair(c,(81,-136,103,-232,191,-196,173,-284),BRASS,4,2,206)


def _eye(c, openjaw):
    """Near and far brows wrap a little way under the ear."""
    mark(c,"15 1 Q45 -57 133 -57 Q104 27 53 11 L23 8Z")
    mark(c,"43 5 Q94 21 102 -40 C116 -14 88 24 43 5",RED)
    mark(c,"42 0 Q63 -33 90 -36 Q87 11 42 0",AMBER)
    bloom(c,66,-9,57,0xFFCC58,101+openjaw*43)
    with place(c,0,-7*openjaw):
        shape(c,"16 -12 C-1 -28 26 -75 57 -77 Q90 -61 97 -95 Q101 -66 126 -74 "
              "Q148 -60 171 -88 Q156 -37 101 -36 Q94 -21 72 -25 "
              "C64 -1 29 6 16 -12Z",wash(56,-83,43,-19,0x272330,0x534D4E),4)
        mark(c,"16 -45 C-5 -5 61 17 57 -28 C55 -51 23 -48 36 -25 "
             "Q38 -42 48 -32 C57 -14 28 -8 16 -45 M66 -26 Q97 -32 98 -72 "
             "Q111 -43 94 -29 Q82 -20 66 -26")
        hair(c,(89,-36,114,-59,151,-28,177,-93),K,12,2)
        hair(c,(48,-75,79,-54,90,-91,93,-94),K,6,2)
    hair(c,(74,-17,98,-34,104,-41,149,-62),BRASS,1.8+9*openjaw,2,166)
    mark(c,"23 -62 Q65 -92 38 -120 Q60 -94 23 -62 "
         "M111 -39 Q130 9 99 27 Q144 8 111 -39")


def _bite(c,jaw):
    """Keep the enamel rigid. Lower canines travel with the chin."""
    y=145+101*jaw
    width=1+.17*jaw
    c.scale(width,1)
    shape(c,f"-96 68 C-59 119 -90 {y+31} -23 {y+17} Q0 {y+13} 32 {y+19} "
          f"C98 {y+30} 56 134 95 59Z",wash(0,107,0,y+19,SLATE,0xB5B4B6),5)
    mark(c,f"-96 57 L95 55 Q70 106 68 {y} Q-1 {y-10} -65 {y+2} Q-70 97 -96 57Z")
    mark(c,f"-64 87 Q-46 {y-111*jaw} -56 {y} L55 {y} Q43 {y-111*jaw} 65 87",
         wash(0,103,0,y,0x36333B,0x658996,0xCAE9EF))
    mark(c,f"-51 {y} Q-43 {y-24-49*jaw} 0 {y-23-48*jaw} "
         f"Q53 {y-31-49*jaw} 53 {y}Z",0xB5D6DE,3)
    if jaw>.1:
        mark(c,"-6 98 Q-23 146 0 149 Q21 142 5 98 Q14 131 -3 127Z",K,a=255*jaw)
    for i in (-1,1):
        with place(c,flip=i<0):
            with place(c,0,y):
                shape(c,"0 -6 L11 -31 L21 -12 L34 -37 L46 -17 L55 -50 "
                      "Q73 -24 62 4 Q33 -2 0 -2",W,2)
            shape(c,"1 80 L47 79 L36 117 L22 99 L11 116 L0 91",W,2)
            shape(c,"43 82 L71 77 Q68 102 48 132 Q53 104 43 82",W,2)
    shape(c,"-13 83 Q0 76 13 83 L0 111Z",W,1.7)


def frontal(c,t,yaw,jaw,lift=0):
    """The nose and teeth have more parallax than the eyes or crown."""
    mane(c,t,yaw,lift)
    slate=wash(-76,-175,13,83,0x41494F,SLATE,0x676D72,0x96969B)
    shape(c,"0 -184 C132 -194 188 -73 144 9 Q116 46 94 61 Q83 126 3 108 "
          "Q-90 128 -103 53 Q-165 17 -157 -63 Q-144 -185 0 -184Z",slate,5)
    for i in (-1,1):
        with place(c,yaw*32,0,flip=i<0):
            c.scale(1-i*yaw*.24,1)
            mark(c,"85 -109 Q146 -169 174 -160 Q217 -147 226 -196 "
                 "C215 -124 188 -150 156 -100 Q143 -64 89 -60",SLATE)
            hair(c,(83,-106,109,-205,171,-120,217,-173),K,12,2)
            mark(c,"230 -196 C212 -104 192 -148 180 -94 Q161 -63 139 -97 "
                 "C131 -122 167 -132 160 -102 Q168 -109 155 -108 Q141 -127 143 -91 "
                 "Q169 -55 185 -117 Q222 -130 230 -196")
            _horn(c)
    with place(c,59*yaw,0):
        for i in (-1,1):
            with place(c,flip=i<0):
                c.scale(1-.47*yaw*i,1)
                mark(c,"80 58 Q90 11 105 21 Q144 15 140 -37 C174 22 101 24 80 58")
                _eye(c,jaw)
        mark(c,"0 -185 C4 -119 26 -108 0 -74 C-25 -103 -4 -117 0 -185Z",RED)
        mark(c,"0 -71 L11 -57 L0 -42 L-11 -56Z",AMBER)
    with place(c,116*yaw,-12*jaw):
        c.scale(1-.2*abs(yaw),1)
        _bite(c,jaw)
        shape(c,"-104 37 Q-77 33 -79 54 Q-43 32 -30 32 Q-2 -22 29 28 Q52 47 86 35 "
              "Q93 64 81 79 Q64 96 0 84 Q-77 94 -88 72Z",slate,0)
        mark(c,"-104 27 C-75 12 -109 90 -50 88 Q0 83 57 90 Q92 90 94 48 "
             "Q90 24 118 19 Q79 24 85 53 Q86 90 52 82 Q0 75 -56 82 "
             "Q-87 85 -88 52 Q-89 20 -104 27")
        mark(c,"-38 38 C-33 -5 31 -21 39 39 Q2 -20 -38 38 M-42 35 Q-23 31 -11 47 "
             "Q-29 33 -42 35 M41 28 Q25 27 14 44 Q28 32 41 28")
        mark(c,"-54 54 Q-50 11 0 51 Q41 10 52 49 C65 81 27 65 0 77 Q-57 81 -54 54")
        for i in (-1,1):
            with place(c,flip=i<0):
                mark(c,"9 69 C-2 44 39 32 39 56 Q38 66 20 63 Q22 50 32 57 "
                     "Q21 58 32 60 C48 52 17 35 9 69",0xCFD1CD)


def _teeth(c):
    for i,(x,y,h,w) in enumerate(((58,44,26,17),(78,48,28,19),(98,49,30,18),
                                  (118,47,33,20),(143,42,69,26),(171,29,57,23))):
        with place(c,x,y,1,-5*i):
            shape(c,f"-2 -8 Q{w*.6} 6 -3 {h} Q{w+4} 19 {w} -9",
                  wash(0,-5,6,h,0xB0AFB5,W),1.9)


def profile(c,t,jaw,lift=0):
    """A lifted snout and a mandible swinging back under the cheek."""
    for j,(x,y,angle,s) in enumerate(((-103,-109,69,1.19),(-79,-137,37,1.29),
                                       (-148,-69,18,1.22),(-126,-8,-5,1.1),
                                       (-99,43,-15,.97),(-106,90,-28,.91))):
        with place(c,x,y,s,angle+6*sin(t*6+j)+lift*(39-j*7),True):
            _curl(c,t,j+3,lift)
    coat=wash(-63,-110,22,172,0x353439,SLATE,0x777D82,0x9C9CA2)
    shape(c,"-106 -98 Q23 -171 86 -94 Q136 -40 128 -26 Q80 28 9 49 "
          "L15 134 Q-68 170 -119 44 Q-137 -10 -106 -98Z",coat,4)
    # Stretch the oral membrane between the hinges while the incisors rotate.
    drop=84+65*jaw
    shape(c,f"-50 -11 Q56 -15 108 21 C61 49 24 {drop-33} {91-35*jaw} {drop} "
          f"Q-27 {drop-9} -50 67Z",wash(32,49,63,drop,0x617986,0xCEE7E8),4)
    with place(c,14,48,1,jaw*33):
        for x,y,h in ((58,44,22),(80,45,25),(97,49,27),(114,50,32),(141,48,37),(163,40,29)):
            with place(c,x,y):
                shape(c,f"-12 5 Q-4 -9 1 -{h} Q14 -12 11 8Z",W,2)
        shape(c,"-104 65 C-16 63 -17 99 26 72 C46 52 153 91 179 29 "
              "Q106 57 59 41 Q7 40 0 3 L-26 4",coat,4)
        hair(c,(32,40,51,24,122,69,177,33),K,8,2)
        hair(c,(-119,25,-62,70,48,111,67,61),K,12,2)
    with place(c,0,0,1,-13*jaw):
        _teeth(c)
        shape(c,"-83 -44 Q-16 -105 56 -62 Q102 -48 120 -16 C191 -47 215 -30 204 13 "
              "Q181 16 153 37 Q132 58 73 49 Q-5 34 15 87 Q-64 97 -83 -44",
              wash(137,-74,148,50,SLATE,0x73787B,0xB7B3B4),0)
        hair(c,(16,109,-17,-45,118,121,197,8),K,10,2)
        hair(c,(119,-10,124,-17,175,-54,209,-27),K,7,2)
        hair(c,(208,-26,221,-14,200,13,175,25),K,7,1)
        shape(c,"175 -33 Q219 -84 226 -56 Q226 -38 207 -15 Q201 -37 175 -33Z",K,3)
        mark(c,"201 -45 Q226 -60 211 -35 Q215 -50 201 -45",W)
        mark(c,"-29 -52 Q43 -105 103 -54 Q126 -32 147 -32 Q127 -23 96 -15 "
             "Q48 16 -29 -52")
        mark(c,"42 -27 Q61 -10 98 -25 Q73 -4 42 -27",RED)
        mark(c,"59 -30 L96 -44 Q96 -19 59 -30",AMBER)
        bloom(c,78,-31,54,0xFFDA69,113)
        shape(c,"-79 -100 C-36 -130 19 -50 58 -108 C101 -113 133 -64 98 -40 "
              "Q66 -57 53 -34 Q32 -28 19 -46 Q-30 -33 -79 -100Z",DUSK,5)
        mark(c,"22 -50 C29 -94 83 -94 76 -63 Q75 -44 61 -55 "
             "C84 -66 43 -93 22 -50 M-49 -82 Q33 -9 47 -98 Q3 -55 -49 -82")
        hair(c,(39,-23,28,-61,-7,-52,-69,-102),BRASS,6,2,217)
        hair(c,(109,-76,87,-111,43,-102,31,-161),RED,11,2)
    with place(c,70,6,.91,-20,True):
        _horn(c)
    shape(c,"-39 -85 C-84 -92 -139 -47 -202 -60 Q-155 1 -82 0 Q-44 -10 -55 -39",
          SLATE,0)
    hair(c,(-35,-84,-94,-119,-140,-39,-212,-72),K,8,2)
    mark(c,"-211 -70 Q-157 -13 -128 -33 C-117 -59 -77 -38 -93 -20 Q-88 -44 -110 -34 "
         "C-138 -16 -105 9 -73 -7 Q-145 21 -131 -28 Q-181 -15 -211 -70")
    hair(c,(-90,-1,-60,-8,-58,6,-38,-39),K,8,2)
    with place(c,-123,59,.86,19,True):
        _curl(c,t,2)
    with place(c,-70,112,.73,-11,True):
        _curl(c,t,-1)
    with place(c,-72,174,.58,42,True):
        _curl(c,t,1)

