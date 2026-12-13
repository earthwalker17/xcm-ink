"""Nian in human and animal poses. Local origin at the bridge of the nose."""
from math import sin, cos

from xcm.engine.brush import place
from .strokes import K, W, RED, GOLD, wash, mix, mark, shape, oval, bloom, hair
from .portrait import face
from .gesture import costume, hands

PEARL = 0xC2CDCF
SKIN = 0xF3E6E4
INK = 0x302B34


def _locks(c, t, wind, glow, back=False, turn=0):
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
            if wind and not back:
                drift = side*turn*wind
                hair(c,(74,-88,225-64*drift,124,311-214*drift,-203,
                        397-283*drift,51+153*max(0,drift)),base,176,2,wind*184)
            for j,(x,y,u,v,h,k,m,n,width) in enumerate(strands):
                length = .3+.7*min(1,abs(n-y)/160+j*.07)
                wave = sin(4*t-length*2+side+j*.76)
                flutter = sin(5*t-3*length+side*j)
                # At full lift each tip curls in a different direction.
                lift = wind*(.92+.08*wave)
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
    hair(c, tail, INK, 27, 4)
    _flame(c, tail[-2],tail[-1],t)
    _limb(c, x+57, 132, 19*flex, shadow)
    if side:
        _limb(c,37+78*abs(side),163,-16+13*flex,shadow)
    oval(c, x, 119, 203, 159, shadow)
    shape(c, f"124 4 Q-4 -108 {x} -25 C{x-240} -43 {x-226} 205 {x-139} 244 "
          f"Q{x} 209 -13 293 Q193 300 124 4Z",fur,7)
    _limb(c,x-110,158,9-23*flex,fur)
    _limb(c,-200+148*abs(side),178,11-22*flex,fur)
    if not side:
        _limb(c,200,178,-13+22*flex,fur)
    _flame(c, x-167,242,t+1,.95)
    _flame(c, 148,240,t+3,1.2)
    c.restore()


def _mane(c,t,side):
    ripple = sin(8*t)
    for i in (-1,1):
        c.save()
        c.scale(i,1)
        for j in range(7):
            c.save()
            c.rotate(-76+j*27 + sin(6*t+i+j)*4)
            c.translate(125, -14)
            c.scale((1+.11*sin(i*j)-.23*side*i) * (1-.1*abs(j-3)),1)
            shade = wash(8,-62,158,96,INK,0x595055 if j%2 else 0x474344,K)
            mark(c, "-116 -112 Q99 -91 83 10 Q31 85 -39 88Z")
            shape(c, "-12 77 C-134 -21 41 -176 116 -81 Q182 1 241 -54 Q231 29 139 5 "
                  "Q81 -9 81 23 Q136 11 141 87 Q87 39 36 83 Q8 98 -12 77Z",
                  shade,7)
            hair(c,(2,48,2,-38,193,102,231,-49+17*ripple),GOLD if j%3==1 else INK,8,3,158)
            mark(c, "24 69 C118 24 38 -86 -6 -18 Q-29 16 5 29 Q24 34 24 5 "
                 "Q16 28 2 11 Q-10 -25 19 -20 C56 -16 64 36 24 69")
            hair(c, (23, -76,118,-156,188,-19,201,-144+ripple*15),K,12,5)
            c.restore()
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
    mark(c, "0 -190 L16 -82 L0 -52 L-16 -82Z",RED)
    mark(c,"0 -53 L13 -40 L0 -25 L-13 -40Z",0xFFF5C0)
    c.restore()
    c.save()
    c.translate(dx,0)
    c.scale(1-.32*abs(side),1)
    c.save()
    c.translate(0,100)
    c.scale(1, .80+.83*openjaw)
    shape(c, "-87 0 Q-88 115 -61 112 L4 109 Q63 129 77 97 L87 0Z",slate,7)
    mark(c,"-80 0 L81 0 L64 96 L-70 99Z",K)
    mark(c,"-60 9 Q-32 81 0 40 Q25 63 58 14 L59 97 L-66 93Z",0x9EBEC7)
    for j in range(7):
        x=-75+j*21
        a = 55 if j in (0,6) else 40
        shape(c, f"{x} 8 Q{x+2} {a-5} {x+13} {a} L{x+24} 9Z",W,3)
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


def beast(c,x,y,s=1,*,t=0,tilt=0,side=0,openjaw=0,full=True):
    """The beast shares Nian's forehead sigil and hooked, flaring eye line."""
    c.save()
    c.translate(x,y)
    c.rotate(tilt)
    c.scale(s,s)
    if full:
        _beast_body(c,t,side)
    c.translate(-77*side,0)
    _mane(c,t,side)
    c.translate(34*side,0)
    _feral(c,t,side,openjaw)
    c.restore()


def _arms(c, arms, wound):
    for i in (-1, 1):
        c.save()
        c.scale(i, 1)
        shape(c, "136 206 Q187 211 206 381 L155 394 Q130 312 120 257Z", SKIN, 4)
        if wound or i<0:
            shape(c, "122 243 Q155 258 185 250 L202 372 Q183 387 148 382Z", W, 3)
            mark(c, "132 271 Q166 295 190 280 M139 323 Q151 305 192 302 M144 350 "
                 "Q168 335 194 335", INK, 2)
        if arms=='carry' or (i<0 and arms=='candy'):
            tx = 26 if arms=='candy' else 107
            yy = 350 if arms=='candy' else 406
            shape(c, f"151 359 Q191 328 208 385 Q216 432 {tx} {yy+15} "
                  f"L{tx} {yy-17}Z", INK, 4)
        else:
            shape(c, "153 370 Q189 390 201 346 Q214 383 187 512 L152 512Z", INK, 4)
            shape(c, "156 499 Q138 526 150 548 L161 529 Q168 563 179 555 Q197 542 182 504Z",
                  SKIN, 3)
        c.restore()
    if arms=='carry':
        for x,y in [(-75, 334),(-4, 321),(72,332)]:
            oval(c,x,y,39,34,0xDFA5A1)
            oval(c,x,y,39,34,K,w=2.2)
        shape(c, "-165 337 Q0 314 165 337 Q152 466 4 471 Q-135 466 -165 337Z",
              wash(-150, 0, 168, 14, 0x7C7176, 0xC4ACA3, 0x8F8286), 4)
        for x in range(-141, 149, 36):
            mark(c, f"{x} 345 L{int(x*.78)} {round(461-x*x*.002)}", INK, 2, 158)
        mark(c, "-161 351 Q8 334 161 354", INK, 4)
        for i in (-1,1):
            c.save()
            c.scale(i,1)
            shape(c, "140 410 Q116 378 89 384 L123 403 Q57 414 80 419 Q45 441 99 439 "
                  "L83 450 Q126 448 149 420Z", W, 3)
            c.restore()
    if arms=='candy':
        mark(c, "-35 374 L64 100",INK,5)
        for j in range(6):
            x, y = 62-12*j, 101+34*j
            oval(c, x, y, 20, 20, 0xB3454B)
            oval(c, x-5, y-8, 10, 6, 0xE8857E)
            oval(c, x+7, y-9, 4, 4, W)
        shape(c, "-59 354 Q-59 286 -30 311 Q14 296 1 315 Q11 325 -5 329 "
              "Q3 343 -10 346 L-22 361Z", W)
        mark(c, "-25 321 L0 317 M-28 332 L-9 331 M-33 342 L-8 341", INK, 2)


def _robe(c, t, wound, wind):
    shape(c, "-88 405 Q-160 680 -218 1040 Q0 1139 234 1043 Q139 620 86 405Z",
          wash(-204, 611, 212, 668, INK, 0x545258, INK), 5)
    for i in (-1,1):
        c.save()
        c.scale(i, 1)
        f = 35*sin(4*t+i)+wind*164
        shape(c, f"22 436 Q{104+f:.1f} 900 {112+f:.1f} 1083 Q{171+f:.1f} 1056 "
              f"{284+f:.1f} 1088 Q170 739 101 405Z", 0x748C8C, 6)
        c.restore()
    shape(c, "-51 86 L-56 167 Q-64 189 -140 189 Q-159 237 -102 320 L-89 427 "
          "Q0 461 93 427 L105 330 Q170 235 143 191 Q51 183 53 165 L50 89Z",
          W if wound else wash(0, 189, 0, 406, 0xEAE9EB, PEARL, 0x8D9E9F), 4)
    if wound:
        for y in range(206,435,40):
            mark(c, f"-106 {y} Q8 {y+48} 108 {y-4}", INK, 3)
        shape(c, "-149 185 Q-101 196 87 404 L98 341 Q-56 163 -81 174Z", W, 3)
        shape(c, "130 172 Q-3 201 -110 286 L-95 347 Q28 221 163 205Z", W, 3)
        mark(c, "141 191 Q19 220 -101 319", INK, 3)
    else:
        for i in (-1, 1):
            c.save()
            c.scale(i, 1)
            mark(c, "0 220 Q4 181 52 145 Q65 200 0 220", 0x534D55)
            shape(c, "51 167 Q113 221 226 143 Q223 187 188 234 Q158 284 61 283",
                  wash(76, 190, 163, 281, 0xECEDF1, 0x9FAFB2), 3)
            mark(c, "72 278 Q144 278 177 212 Q194 169 226 143 Q208 173 192 225 "
                 "Q160 293 72 278")
            mark(c, "77 255 Q133 232 127 213 Q120 198 154 183 M7 341 Q63 286 69 191",
                 INK, 2.6, 154)
            c.restore()
        shape(c, "-20 295 Q-46 285 -32 313 L-6 358 Q0 363 6 355 L35 307 Q43 287 20 294 "
              "Q9 281 0 303 Q-6 283 -20 295", W, 1, PEARL)
        shape(c, "-98 386 Q-45 392 0 443 Q45 391 98 386 L92 433 Q47 436 0 479 "
              "Q-46 434 -95 433Z", W, 4)
        mark(c, "-87 426 L-39 443 L-75 414 L-37 432 M30 443 L72 407 L67 426 L83 414", INK, 4)


def girl(c,x,y,s=1,*,t=0,blink=0,gaze=0,tilt=0,glow=0,wounded=False,arms='down',
         full=True,smile=0,look=0,wind=0,fierce=0,mouth=0,scars=False,yaw=0,
         pitch=0,brow=0,focus=0,shade=0,reach=None,nod=0):
    """Translate the torso once. Pivot the head and hair together above the neck."""
    with place(c,x,y,s):
        with place(c,0,nod,1,tilt):
            _locks(c,t,wind,glow,True,yaw)
        if full:
            if reach:
                costume(c,reach,shade)
            else:
                _robe(c,t,wounded,wind)
        with place(c,0,nod,1,tilt):
            _locks(c,t,wind,glow,turn=yaw)
            face(c,t,blink=blink,gaze=gaze,look=look,glow=glow,scars=wounded or scars,
                 smile=smile,fierce=fierce,mouth=mouth,wind=wind,yaw=yaw,pitch=pitch,
                 brow=brow,focus=focus,shade=shade)
        if full:
            if reach:
                hands(c,reach,shade)
            else:
                _arms(c,arms,wounded)
