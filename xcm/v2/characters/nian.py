"""Nian in human and animal poses. Local origin at the bridge of the nose."""
from math import sin, cos

from .strokes import K, W, RED, GOLD, wash, mix, mark, shape, oval, bloom, hair, path

PEARL = 0xC2CDCF
SKIN = 0xF3E6E4
INK = 0x302B34


def _locks(c, t, wind, glow, back=False):
    # Each group follows a slightly different wave, trailing behind the head.
    black = mix(0x08070C, 0xFBF7E3, glow)
    sheen = mix(0x4A444F, 0xFFAFC1, glow)
    slate = mix(0x312C37, 0xA0F3FB, glow)
    shade = wash(-148, -89, 136, 204, black, slate, black, sheen)
    if glow>.6:
        p=61*sin(5*t)
        iridescence = wash(-19,-193+p,61,186+p,0xAFE6EB,0xEEE59F,0xE8B7F2,
                           0xB0BDF9,0xA5EEE2,0xF6FCBC,0xFFBBD6)
        shade=wash(-17,-197,13,221,0xC0A4FA,0x91DFE9,0xFFFFE1,0xFFB5DB)
    for i in (-1, 1):
        c.save()
        c.scale(i, 1)
        f = sin(4*t+2*i)
        g = sin(5*t+i)
        b = 170*wind
        if back:
            mark(c, "0 -66 C151 -176 211 -59 183 41 C169 153 323 171 239 349 "
                 "Q175 478 0 517Z", wash(0, 28, 0, 494, black, slate, black))
            curves = [
                (124, -51, 320+b, 36, 62+b, 124, 358+22*f+b, 193-178*wind+36*g, 132),
                (157, 40, 205+b, 209, 337+b, 104, 318+22*g+b, 330-206*wind+58*f, 117),
                (161, 61, 121+b, 212, 457+b, 304, 225+b, 451+46*f-258*wind, 96),
                (114, 91, 297+b, 134, 82+b, 373, 275+35*g+b, 486-285*wind, 125),
                (169, 8, 164+b, 218, 309+b, 197, 320+b+23*f, 80-80*wind-44*g, 47),
            ]
        else:
            curves = [
                (6, -165, 103, -244, 126+b*.5, -112, 167+b*.4, -199+18*f, 70),
                (75, -157, 203, -161, 114+b, -20, 259+b*.5, -109+23*g, 71),
                (109, -94, 190, -21, 230+b, -125, 279+b, 19-25*wind+27*f, 68),
                (151, -41, 136+b, 11-98*wind, 281+b, -27, 245+b, 128-131*wind+34*g, 65),
                (143, -11, 225+b, -48, 304+b, 87, 224+b+34*g, 119+31*f-80*wind, 23),
                (48, -165, 193, -184, 134+b, -53, 233+b*.6, -126+22*f, 31),
            ]
        for j, (*coords, width) in enumerate(curves):
            if i < 0:
                coords[-2] += 16*sin(j)
                coords[-1] -= 13*cos(j)
            base = iridescence if glow>.6 else black
            hair(c, coords, base if j % 3 else shade, width, 6)
            x, y, u, v, h, k, m, n = coords
            hair(c, (x, y-10, u-9, v-14, h+5, k-13, m, n), sheen,
                 width*.25, 4, 135)
            hair(c, (x, y, u+12, v+5, h+16, k+7, m+f, n+g), black, width*.16, 2, 201)
        c.restore()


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


def _eye(c, blink, gaze, look, fierce, wound):
    # Local space is the right side of the drawing. The upper lid has a red rim.
    c.save()
    c.translate(57, 0)
    c.rotate(fierce*-8)
    c.save()
    c.translate(0, 10*blink)
    c.scale(1, max(.02, 1-blink))
    outline = "-35 10 Q-28 -12 -9 -15 Q29 -18 45 -28 Q35 24 -15 17 Q-25 16 -35 10Z"
    mark(c, outline, W)
    c.save()
    c.clipPath(path(outline), doAntiAlias=True)
    x = -4+gaze*17
    y = look*10
    oval(c, x, y, 12, 13, wash(0, -11, 0, 12, K, 0x928B92, 0x514C54))
    oval(c, x, y, 12, 13, K, w=2.4)
    oval(c, x+.5, y, 5.4, 6.6, K)
    oval(c, x-4, y-5, 2.1, 2.1, W, 242)
    c.restore()
    mark(c, "47 -27 Q36 26 -21 16 Q-2 23 26 13 Q45 2 47 -27", K)
    mark(c, "48 -28 Q43 0 21 17 Q43 11 48 -28 M-28 -9 Q-17 -29 8 -28 Q36 -26 47 -33 "
         "Q38 -19 28 -20 Q-19 -17 -28 -9", RED)
    mark(c, "-31 -9 Q-18 -33 11 -28 Q-12 -28 -31 -9 M-38 11 Q-27 7 -30 13Z")
    c.restore()
    c.save()
    c.translate(0, 5*blink)
    c.scale(1, 1-.88*blink)
    mark(c, "-34 11 Q-28 -14 -8 -17 C13 -22 36 -17 55 -38 Q48 -18 19 -14 "
         "C-8 -11 -20 -20 -34 11")
    c.restore()
    if blink:
        mark(c, "-34 7 Q16 14 48 -16 Q30 16 -34 7", RED, a=230*blink)
        mark(c, "-34 9 Q5 16 52 -11 Q29 16 8 15Z", K, a=255*blink)
    if wound:
        mark(c, "10 31 L45 20 M16 37 L34 32 M22 48 L42 53", INK, 1.2, 146)
    c.restore()
    c.save()
    c.translate(15, -23+fierce*8)
    c.rotate(fierce*9+1.5*blink)
    mark(c, "0 0 Q8 -26 81 -40 C51 -31 14 5 0 0")
    hair(c, (2, -4, 27, -30, 55, -30, 85, -42), K, 2.1, 2)
    c.restore()


def _face(c, t, blink, gaze, look, glow, wounded, smile, fierce, mouth, wind):
    rim = mix(0x09080D, 0xF4ECC9, glow)
    glint = mix(0x4F4C59, 0xF9A4DE, glow)
    oval(c, 0, -47, 153, 161, rim)
    f = sin(t*3.5)
    for i in (-1, 1):
        c.save()
        c.scale(i,1)
        shape(c, "79 21 Q132 -28 181 -40 C145 -3 145 43 93 56Z",
              wash(139, -20, 138, 46, SKIN, W), 3.6)
        mark(c, "104 21 Q138 -11 161 -24 Q139 -8 127 8 Q143 -4 119 28 Q131 8 123 12Z")
        c.save()
        c.translate(102, 51)
        c.rotate(-10+5*i*f-36*wind)
        oval(c, 0, 22, 1.1, 27, INK)
        oval(c, 0, 51, 10, 12, 0x9B1727)
        oval(c, -2, 48, 7, 6, RED)
        bloom(c, -4, 47, 9, 0xFF9C96, 154)
        c.restore()
        c.restore()
    shape(c, "0 -157 Q130 -101 115 15 Q110 76 23 130 Q6 144 0 144 "
          "Q-11 141 -26 128 Q-108 77 -115 15 Q-133 -104 0 -157Z",
          wash(0, -122, 0, 102, W, 0xE4CFCA, SKIN, W), 2.6)
    mark(c, "-32 123 Q0 148 30 123 Q7 146 0 146 Q-9 147 -32 123")
    bloom(c, 0, -57, 47, 0xE58878, 92)
    mark(c, "0 -104 C20 -87 7 -81 0 -20 C-6 -81 -20 -87 0 -104",
         wash(0, -104, 0, -19, 0xE67B6A, RED, 0xD75050))
    mark(c, "-3 45 Q-11 48 -1 58 Q-4 54 -3 45 M-2 58 Q-11 52 -6 49Z")
    if fierce > .15:
        mark(c, "-12 -21 Q-6 -18 -6 2 Q-9 -14 -12 -21", K, a=255*fierce)
    if wounded:
        mark(c, "-84 58 L-49 33 M-65 44 L-37 30 M30 93 L44 98 M41 90 L49 92",
             INK, 1.5, 171)
    if smile > 0:
        mark(c, f"-28 74 Q-4 {75+11*smile:.1f} 27 74 Q3 {81+10*smile:.1f} -28 74")
        mark(c, "-30 75 Q-26 68 -21 72 Q-25 71 -27 75 M27 75 L21 72 Q27 70 27 75")
    else:
        c.save()
        c.translate(0, 82)
        c.scale(1, .5+mouth)
        shape(c, "-20 1 Q-6 -6 8 -4 Q21 -3 20 5 L-19 5Z", W, 2.3)
        mark(c, "-19 5 Q-30 0 -6 -4 Q-25 0 -12 5 M16 5 Q23 -2 7 -3 Q26 -4 20 5")
        c.restore()
    for i in (-1, 1):
        c.save()
        c.scale(i,1)
        _eye(c, blink, gaze*i, look, fierce, wounded and i>0)
        c.restore()
    # Black hair divides off centre. The wet veils catch light at their edge.
    mark(c, "-4 -144 C-66 -86 -138 -86 -104 23 Q-159 -57 -116 -131 C-106 -167 "
         "-34 -228 4 -181 C59 -211 157 -139 132 -30 Q125 -76 -4 -144", rim)
    mark(c, "1 -145 C72 -116 130 -44 99 35 C137 -31 144 -111 1 -145", rim)
    hair(c, (-92,-45,-155,-117,-28,-234,0,-150), glint, 26, 5, 123)
    hair(c, (-114, 10,-141,-71,-17,-120,-7,-164), glint, 18, 6, 160)
    hair(c, (5,-151,100,-119,125,-21,102,30), glint, 7, 4, 143)
    hair(c, (5,-143,44,-97,26,-69,8,-28+5*f), rim, 5, 5)
    hair(c, (-3,-143,-19,-89,-137,-50,-111-9*f,48), rim, 4, 4)
    hair(c, (-5,-145,-10,-103,-37,-81,-61,-62), rim, 3.5, 4)
    hair(c, (2,-170,-23,-250,-67-18*f,-234,-86,-211), rim, 11, 5)
    hair(c, (-7,-180,-41,-203,-91,-134,-115,-78), W, 8, 5, 110)
    hair(c, (11,-173,39,-195,52,-180,86,-140), W, 6, 4, 122)

def _palm(c, gesture):
    if gesture == 'fist':
        shape(c, "-35 21 C-55 -6 -69 -29 -52 -38 Q-46 -55 -33 -48 Q-21 -64 -9 -52 "
              "Q1 -58 8 -47 Q30 -42 31 -6 Q35 9 23 27Z", SKIN, 4)
        mark(c, "-33 -47 Q-26 -43 -28 -13 Q-23 -36 -33 -47 M-10 -52 Q-3 -35 -9 -11 "
             "Q-2 -29 -10 -52 M9 -46 Q16 -39 14 -15 Q21 -40 9 -46")
    else:
        shape(c, "-25 19 Q-37 10 -39 -11 C-50 -30 -61 -37 -51 -42 Q-48 -45 -26 -23 "
              "L-30 -87 Q-29 -101 -22 -85 L-15 -40 L-9 -104 Q-5 -118 0 -104 L0 -40 "
              "L12 -92 Q19 -107 20 -88 L14 -39 L29 -72 Q37 -81 36 -65 L24 -13 "
              "Q24 6 13 20Z", SKIN, 3)
        mark(c, "-29 -21 Q-8 -25 1 -1 Q-10 -26 -29 -21 M4 -27 L16 -21 L7 -26")
    shape(c, "-32 10 Q-1 0 26 15 L27 66 L-32 58Z", INK, 3)


def _arms(c, t, arms, lift, wound):
    for i in (-1, 1):
        c.save()
        c.scale(i, 1)
        if arms=='pray':
            shape(c,"153 204 Q202 253 228 344 Q237 405 176 397 L147 337 L117 254Z",SKIN,4)
            shape(c,"13 258 Q67 249 103 301 L225 353 Q230 416 169 400 L7 322Z",INK,3)
            shape(c,"0 211 L4 104 Q16 91 19 131 Q29 105 31 150 Q44 117 48 182 "
                  "L62 164 L47 240 L74 273 Q26 288 0 272Z", W, 3)
            mark(c,"15 194 L19 132 M26 185 L32 143 M45 202 L45 165", K, 2)
        elif arms in ('face','raised') or (arms=='fist' and i<0):
            f = 1 if arms=='face' else 0
            x, y = (229-98*f, 99+18*f-50*lift)
            if arms=='fist':
                x,y=188+19*sin(6*t),232-103*lift
            shape(c, "160 185 Q184 201 225 345 Q249 419 194 417 Q156 408 144 301 L123 225Z",
                  SKIN, 4)
            shape(c, f"{x-28:.1f} {y+14:.1f} L{x+24:.1f} {y+11:.1f} L223 363 "
                  "Q233 442 171 409 L164 375Z", wash(113, y, 234, 398, K, INK), 4)
            c.save()
            c.translate(x, y)
            _palm(c, arms)
            c.restore()
        else:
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
         full=True,smile=0,look=0,wind=0,lift=0,fierce=0,mouth=0,scars=False):
    """The eye line is y=0. Gesture and look are independent of the camera."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    _locks(c, t, wind, glow, True)
    if full:
        _robe(c,t,wounded,wind)
    c.save()
    c.rotate(tilt)
    _locks(c, t, wind, glow)
    _face(c,t,blink,gaze,look,glow,wounded or scars,smile,fierce,mouth,wind)
    c.restore()
    if full:
        _arms(c,t,arms,lift,wounded)
    c.restore()
