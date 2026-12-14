"""Nian in human and animal poses. Local origin at the bridge of the nose."""
from math import sin, cos

from xcm.engine.brush import place
from .strokes import K, W, RED, GOLD, wash, mix, mark, shape, oval, bloom, hair
from .portrait import face
from . import prowl
from .gesture import costume, hands

PEARL = 0xC2CDCF
SKIN = 0xF3E6E4
INK = 0x302B34


def _locks(c, t, wind, glow, back=False, turn=0, prayer=False):
    """Each lock springs from a fixed root. Length delays both lift and recoil."""
    black = mix(0x07060B, 0xFFFADE, glow)
    shine = mix(0x5A535C, 0xFFC3D5, glow)
    light = wash(-35,-196,51,214,0xB6E5ED,0xFFEEB9,0xE0A5F3,0x90ECE2,0xFFB9CB)
    base = wash(0,-42,0,221,black,mix(0x39353B,0xADEAE9,glow),mix(0x968F96,W,glow))
    for side in (-1, 1):
        with place(c,flip=side<0):
            if back:
                mark(c,"-6 -72 C105 -184 181 -88 178 31 Q151 110 180 148 "
                     "Q251 248 185 414 L-6 470Z",base)
                strands = [
                    (132,-52,226,-27,107,78,193+20*side,136,68),
                    (134,-9,198,129,292,90,275,221,53),
                    (134,24,128,173,309,147,227,355,41),
                    (106,16,94,107,163,90,100,148,27),
                    (159,56,131,153,288,199,243,334,73),
                ]
            elif side < 0:
                strands = [
                    (2,-188,79,-261,113,-122,148,-205,42),
                    (26,-142,122,-192,176,-136,189,-79,66),
                    (106,-128,205,-125,163,-4,241,-79,77),
                    (122,-38,171,-15,218,16,228,-18,41),
                    (137,-8,200,-50,268,-2,237,93,71),
                    (129,10,217,-14,246,55,194,98,43),
                    (135,-23,174,-51,235,-34,255,43,17),
                ]
            else:
                strands = [
                    (0,-193,71,-247,103,-138,174,-206,49),
                    (34,-145,133,-255,218,-110,190,-66,63),
                    (87,-113,235,-153,166,-13,251,-70,101),
                    (117,-65,165,0,218,-70,256,1,58),
                    (147,-21,140,130,282,161,279,57,51),
                    (157,-6,163,53,244,16,236,83,27),
                    (157,12,157,71,224,176,279,85,12),
                ]
            if prayer:
                # The lifted wrists leave a crescent of paper behind each palm.
                # The far ends uncurl while the hands move in.
                reach=103*wind-5+5*sin(t*4+side)
                curl=16*sin(t*3.5+side)
                if back:
                    strands=[
                        (115,-43,142,34,211,44,175,102,47),
                        (115,1,131,89,235+reach,171,287+reach,78+curl,49),
                        (141,39,181,146,244+reach,86,280+reach,247+curl,37),
                        (106,16,94,107,163,90,100,148,27),
                        (147,32,149,170,247+reach,91,238+reach,284,57)]
                else:
                    strands[2:] = [
                        (96,-119,191,-138,157,-39,244+reach,-98+curl,77),
                        (111,-62,161,13,207,-89,246+reach,-1+curl,51),
                        (116,-11,192,-45,281+reach,-8,242+reach,76+curl,64),
                        (142,12,165,63,234+reach,-86,257+reach,51,24),
                        (151,13,188,-33,281+reach,-8,230+reach,88+curl,11)]
            if wind and not back and not prayer:
                drift = side*turn*wind
                hair(c,(74,-88,225-64*drift,124,311-214*drift,-203,
                        397-283*drift,51+153*max(0,drift)),base,176,2,wind*184)
            for j,(x,y,u,v,h,k,m,n,width) in enumerate(strands):
                length = .3+.7*min(1,abs(n-y)/160+j*.07)
                wave = sin(4*t-length*2+side+j*.76)
                flutter = sin(5*t-3*length+side*j)
                # At full lift each tip curls in a different direction.
                lift = wind*(.92+.08*wave)
                if prayer:
                    lift *= .15
                if back:
                    fan = ((204,108,293,-12,351,69),
                           (209,169,369,15,412,193),
                           (240,180,344,63,377,253),
                           (156,148,258,82,301,174),
                           (157,179,401,75,366,314))
                else:
                    fan = ((78,-271,113,-119,192,-230),
                           (171,-258,159,-49,302,-163),
                           (191,26,331,-261,398,-38),
                           (186,97,371,-150,437,49),
                           (320,182,377,-82,340,147),
                           (166,110,285,102,305,61),
                           (263,135,415,-118,399,-9))
                a,b,d,e,f,g = fan[j]
                trail = turn*wind
                u += (a-u)*lift - side*64*trail
                v += (b-v)*lift
                h += (d-h)*lift - side*214*trail
                k += (e-k)*lift+13*wave+47*lift*sin(2*j+side)
                m += (f-m)*lift - side*283*trail + 12*wave
                n += (g-n)*lift+13*flutter+59*lift*sin(j+side)
                if trail*side>0:
                    n += 153*trail
                if back:
                    hair(c,(x,y,u+2,v+22,h,k+26,m,n+28),base,width*1.35,1,123)
                hair(c,(x,y,u,v,h,k,m,n),light if glow>.6 else black,width,2)
                hair(c,(x,y-6,u-2,v-16,h,k-11,m,n),shine,width*(.34+.29*wind),2,130+59*wind)
                hair(c,(x,y,u+7,v+12,h+12,k+9,m+4,n+4),black,width*.47,2,197)
                if wind and j in (1,3,4):
                    hair(c,(x,y,u,v+21,h+32,k-27,m,n-25),shine,width*.54,2,wind*159)
                if j in (0,2,4):
                    hair(c,(x,y,u,v+width*.51,h+18,k+14,m+4,n+13),black,9,2,178)
                    hair(c,(x,y,u-8,v-width*.49,h+10,k-8,m+3,n-9),shine,6,1,140)
                    for i in range(4):
                        a = i*4-10
                        hair(c,(x,y+a,u+a,v+width*.58,h+a,k+16+a,m+a,n+2*a),
                             black,1.1+i*.36,1,160)
    if not back:
        hair(c,(0,-192,-1,-242,-54,-262,-85+14*sin(t*3),-234),black,10,2)


SLATE = 0x4D555A
FIRE = 0x98EEEE


def _flame(c, x, y, t, scale=1):
    c.save()
    c.translate(x,y)
    c.scale(scale, scale)
    c.rotate(13*sin(t*7))
    mark(c, "0 0 Q25 -19 12 -59 Q27 -38 31 -80 C46 -86 21 -123 76 -155 "
         "Q43 -124 78 -122 C52 -101 111 -81 92 -45 Q74 -71 73 -67 Q86 -27 32 -31 "
         "Q76 -65 58 -77 Q66 -47 0 0", FIRE, a=167)
    c.restore()


def _limb(c, x, y, angle, soot):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    shape(c, "-69 0 Q-46 -86 42 -66 Q115 -18 63 86 Q27 166 34 252 Q64 264 38 291 "
          "Q11 326 -53 302 Q-97 278 -54 234 Q-69 151 -78 110 Q-102 44 -69 0Z",soot,7)
    for i in range(3):
        x = -54+32*i
        shape(c, f"{x} 254 Q{x-9} 292 {x+10} 309 L{x+16} 289",
              INK,4)
    mark(c,"-69 28 C10 36 -40 128 11 116 Q37 113 26 94 Q18 82 10 98 "
         "C11 93 27 100 13 109 Q-8 112 -20 66 Q-36 23 -69 28", GOLD, a=179)
    c.restore()


def _beast_body(c,t,side):
    c.save()
    if side<0:
        c.scale(-1,1)
    # Side view lengthens the torso and exposes the far hind leg.
    x = -400*abs(side)
    flex = sin(8*t)
    fur = wash(-35, 181, -57, 559, 0x666565, SLATE, 0x2A3235)
    shadow = wash(-130, 287, -62, 542, INK, 0x7A777A)
    tail = (x-71,91,x-419,17,x-312,334,x-569+48*flex,296+70*flex)
    if side:
        hair(c, tail, INK, 27, 4)
        _flame(c, tail[-2],tail[-1],t)
    _limb(c, x+57, 132, 19*flex, shadow)
    if side:
        _limb(c,37+78*abs(side),163,-16+13*flex,shadow)
    oval(c, x, 119, 203, 159, shadow)
    shape(c, f"124 4 Q-4 -108 {x} -25 C{x-240} -43 {x-226} 205 {x-139} 244 "
          f"Q{x} 209 -13 293 Q193 300 124 4Z",fur,7)
    if side:
        _limb(c,x-110,158,9-23*flex,fur)
        _limb(c,-200+148*abs(side),178,11-22*flex,fur)
    _flame(c, x-167,242,t+1,.95)
    _flame(c, 148,240,t+3,1.2)
    c.restore()


def _feral(c,t,side,openjaw):
    slate = wash(-53,-133,127,165,0x454C53,0x66656A,0x959499)
    dx=side*76
    shape(c,"0 -203 C189 -240 200 -87 159 40 Q133 84 92 88 Q90 129 63 142 "
          "Q0 167 -59 139 Q-117 127 -103 79 Q-198 65 -158 -96 Q-132 -238 0 -203Z",
          slate, 8)
    c.save()
    c.translate(dx*.49, 0)
    for i in (-1, 1):
        c.save()
        c.scale(i*(1-.18*side*i),1)
        shape(c,"57 -144 C21 -316 213 -224 174 -325 Q224 -292 177 -248 "
              "C155 -218 103 -223 105 -155 Q94 -125 57 -144Z",
              wash(50,-236,122,-170,W,0xADA29C,0xF5EAEA),9)
        hair(c, (57,-146,47,-244,166,-195,168,-265),GOLD,9,3,187)
        shape(c,"107 -92 Q205 -75 210 -194 Q199 -155 171 -168 Q120 -185 111 -132",
              SLATE, 7)
        mark(c, "201 -169 Q178 -104 157 -127 Q143 -141 161 -149 Q143 -153 142 -135 "
             "Q142 -99 184 -126Z")
        mark(c, "13 2 Q61 -66 137 -42 C117 36 55 30 13 2",K)
        mark(c, "60 23 Q102 25 118 -23 Q113 33 60 23",RED)
        mark(c, "41 -5 Q82 -16 96 -42 Q82 24 41 7", 0xFFFABD)
        bloom(c,73,0,64,0xFFF69C,125)
        shape(c,"37 2 C-13 -7 18 -76 63 -67 Q87 -67 94 -93 Q102 -65 142 -77 "
              "Q124 -32 88 -37 C56 -46 71 11 37 2Z",
              wash(63,-74,45,-5,INK,0x645B58),7)
        mark(c,"31 0 Q56 7 57 -25 Q53 -40 41 -29 Q62 -22 36 -5Z "
             "M12 -46 Q60 -86 48 -122 Q69 -81 12 -46 M84 36 Q132 13 131 -16 "
             "Q148 29 107 39 Q89 46 89 83Z")
        c.restore()
    mark(c, "0 -175 C3 -113 22 -112 0 -65 C-22 -112 -3 -123 0 -175Z",RED)
    mark(c,"0 -53 L13 -40 L0 -25 L-13 -40Z",0xFFF5C0)
    c.restore()
    c.save()
    c.translate(dx,0)
    c.scale(1-.32*abs(side),1)
    c.save()
    c.translate(0,100)
    c.scale(1+.38*openjaw, .65+1.12*openjaw)
    shape(c, "-87 0 Q-88 115 -61 112 L4 110 Q63 129 77 97 L87 0Z",slate,7)
    mark(c,"-80 0 L81 0 L64 96 L-70 99Z",K)
    mark(c,"-60 9 Q-32 81 0 40 Q25 63 58 14 L59 97 L-66 93Z",0x9EBEC7)
    for j in range(7):
        x=-75+j*21
        a = 59 if j in (0,6) else 37+6*cos(j*4)
        shape(c, f"{x} 8 Q{x+2} {a-5} {x+13} {a} Q{x+13} 24 {x+24} 9Z",W,3)
        if j<6:
            shape(c,f"{x+10} 92 L{x+19} {97-a} L{x+35} 89Z",W,3)
    c.restore()
    shape(c,"-90 53 Q-129 124 0 108 Q133 125 89 55 Q70 36 35 50 Q0 9 -32 50 "
          "Q-78 42 -90 53",slate,6)
    shape(c,"-38 57 Q0 1 38 57 L38 87 L-38 84Z",slate,5)
    mark(c, "-51 71 Q-37 40 0 70 Q33 37 52 68 C73 99 26 98 0 93 Q-58 109 -51 71")
    for i in (-1,1):
        c.save()
        c.scale(i,1)
        mark(c,"8 86 C14 63 45 61 36 79 Q34 87 22 81 C44 86 23 52 8 86",PEARL)
        c.restore()
    c.restore()


def beast(c,x,y,s=1,*,t=0,tilt=0,side=0,openjaw=0,full=True,stride=0,rear=0):
    """The beast shares Nian's forehead sigil and hooked, flaring eye line."""
    c.save()
    c.translate(x,y)
    c.rotate(tilt)
    c.scale(s,s)
    if abs(side) >= .86:
        with place(c,flip=side<0):
            if rear>.58:
                if full:
                    prowl.rear_up(c,t,rear)
                with place(c,0,0,1,7,flip=True):
                    prowl.profile(c,t,openjaw)
            else:
                if full:
                    prowl.flank(c,t,stride,rear)
                prowl.profile(c,t,openjaw)
    else:
        if full:
            _beast_body(c,t,side)
        c.translate(-77*side,0)
        prowl.mane(c,t,side)
        c.translate(34*side,0)
        _feral(c,t,side,openjaw)
        if full and not side:
            for direction in (-1,1):
                with place(c,flip=direction<0):
                    prowl._leg(c,259,48,-8, wash(179,70,266,313,0x323238,SLATE,0x414045),.09)

    c.restore()


def girl(c,x,y,s=1,*,t=0,blink=0,gaze=0,tilt=0,glow=0,
         smile=0,look=0,wind=0,fierce=0,mouth=0,scars=False,yaw=0,
         pitch=0,brow=0,focus=0,shade=0,reach=None,nod=0,prayer=False,launch=0):
    """Translate the torso once. Pivot the head and hair together above the neck."""
    with place(c,x,y,s):
        with place(c,0,nod,1,tilt):
            _locks(c,t,wind,glow,True,yaw,prayer)
        if reach:
            # The shoulder advances into the dive before the face follows it.
            with place(c,-21*launch,-93*launch,1,16*launch):
                costume(c,reach,shade)
        with place(c,0,nod,1,tilt):
            _locks(c,t,wind,glow,turn=yaw,prayer=prayer)
            face(c,t,blink=blink,gaze=gaze,look=look,glow=glow,scars=scars,
                 smile=smile,fierce=fierce,mouth=mouth,wind=wind,yaw=yaw,pitch=pitch,
                 brow=brow,focus=focus,shade=shade)
        if reach:
            hands(c,reach,shade)
