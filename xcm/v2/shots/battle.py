"""The encampments, clash and duel, staged in increasingly tight planes."""
from random import Random
from math import sin, cos
from functools import lru_cache
from xcm.engine import canvas as sk

from .reed import (K, W, blade, ease, grad, line, mist, orb,
                   phase, loaded, spray, wash)

from xcm.engine.brush import place, key
from ..characters.clans import (PEARL, SHADOW, SILVER, EARTH, youth, elder,
                                fist, sleeve, palm, herald)
from ..characters.strokes import shape as ink, mark, oval, wash as tint, hair


RED, GREEN = 0x8e2830, 0x226b70


@lru_cache(1)
def _armies():
    board = sk.Surface(2000, 920)
    c = board.getCanvas()
    c.scale(1.5, 1.5)
    rng = Random(419)
    for sign, flag in ((-1, GREEN), (1, RED)):
        with place(c, 665, 295, sign):
            for i in range(272):
                x = rng.gauss(26, 293)
                y = rng.uniform(23, 241)-x*.38+abs(x)*.12
                s = rng.uniform(.28, 1.28)
                with place(c, x, y, s, rng.uniform(-14, 23)):
                    hair(c, (1, 1, 40, 37, 114, 63, 310, 140), K, 54, 2, 22)
                    hair(c, (0, 1, 10, 28, 50, 37, 97, 74), K, 19, 2, 103)
                    orb(c, -2, -5, 3, 4, K, 186)
                    blade(c, -10, 2, -7, 6, 11, 17, 8, K, 197)
                    if i % 8 == 0:
                        line(c, [(5, 7), (-9, -35)], 1, K)
                        hair(c, (-9, -33, 9, -25, 1, -19, 27, -9), flag, 14, 1, 223)
                spray(c, 50+i, x, y, 29, 15, 26, 4, K if i%3 else W, 143)
    return board.makeImageSnapshot()


def _stampede(c, n):
    s = 1.04+.31*(1-ease(n, 507, 557))
    grad(c, [0x847f7f, 0xbebabc, 0x8f8787])
    wash(c, 73, W, 81)
    for i, alpha in enumerate((.64, .15, .11)):
        q = s*(1+.09*i*(1-ease(n, 514, 553)))
        c.drawImageRect(_armies(), sk.Rect.MakeXYWH(665-665*q, 255-295*q, 1330*q, 610*q),
                        None, sk.Paint(Alphaf=alpha))
    wash(c, 9, W, 51, -250, -170)
    mist(c, 176, 210, 512, 347, W, 94)
    mist(c, 660, 250, 1085, 810, W, 228*(1-ease(n, 510, 529)))
    if n < 528:
        from .origins import _petal
        _petal(c, 806-17*(n-512), 584-21*(n-512), 1.52, 172+7*n, 132)


def _rider(c, x, y, s, n, side, seed):
    col = RED if side > 0 else GREEN
    t = .13*n+seed*4
    with place(c, x, y+5*sin(2*t)*s, s, -3+4*sin(t), side < 0):
        for j in range(4):
            a = 19 if j<2 else -29
            knee = a+11*sin(t+j*2)
            foot = knee+22*cos(t+j*2)
            line(c, [(a, 0), (knee, 21), (foot, 32+11*cos(t+j*2))], 3.4, K, 172)
            blade(c, a, -2, a, 14, knee, 24, 11, K, 163)
            line(c, [(foot, 32+11*cos(t+j*2)), (foot+4, 34+11*cos(t+j*2))], 4.9, K, 192)
        ink(c, '-37 -14 Q-14 -10 9 -18 C20 -36 32 -40 36 -49 L39 -41 L48 -44 '
            'L46 -39 Q69 -22 65 -19 Q62 -16 46 -21 Q41 -23 37 -12 '
            'Q30 24 -20 10 C-63 15 -61 -1 -74 4 Q-58 -23 -42 -2Z', K, 0, a=176)
        hair(c, (30, -40, 38, -21, 21, -14, 14, -16), 0xaca5a8, 24, 2, 140)
        for j in range(6):
            hair(c, (42, -41+j, 25, -47+j*3, 12, -31, 2+j, -38+j), K, 2, 1, 182)
        hair(c, (-39, -8, -69, -24, -68, 16, -81, 0), K, 11, 2, 148)
        blade(c, -15, 1, -12, -29, 9, -41, 22, K, 212)
        line(c, [(-9,-22), (-13,-6), (5,12)], 6, K, 212)
        orb(c, 6, -39, 7, 9)
        hair(c, (9,-47, 7,-58, -12,-42, -30,-56), K, 4, 1)
        line(c, [(0,-33), (10,-17), (34,-29)], 3.7)
        if seed % 3 != 0:
            alpha = 4*sin(n*.17+seed)
            with place(c, 0, -33, 1, alpha-8):
                line(c, [(-6,0), (95,-77)], 2.3)
                hair(c, (75,-62, 40,-65, 36,-38, -18,-49+alpha), col, 17, 2, 238)
                hair(c, (68,-61, 33,-39, 41,-63, -26,-35-alpha), col, 7, 1, 193)
                hair(c, (62,-60, 29,-54, 28,-70+alpha, 8,-61), col, 4, 2, 180)
        hair(c, (26,29, -68,36, -66,61, -134,50), K, 20, 2, 78)


def _horsemen(c, n):
    grad(c, [0x827e80, 0xcfcacd, 0x454145])
    for i in range(19):
        x = i*105-286
        hair(c, (x,0, x+32,58, (x+640)*.5,118, 640,270), K, 97, 2, 24)
    mist(c, 634, 274, 657, 299, W, 207)
    for sign,color in ((1, RED), (-1, GREEN)):
        with place(c, 0 if sign>0 else 1280, 0, 1, 0, sign<0):
            for j in range(2):
                with place(c, 39+j*156, 77+j*51, 1-.45*j, 3*sin(j+n*.11)):
                    line(c, [(-126,170),(358,-101)],5,K,205)
                    hair(c, (286,-58,214,-40,214,55,-9,51),color,38,2)
                    hair(c, (254,-42,95,14,112,-16,-45,78),color,10,2,176)
                    hair(c, (208,-24,96,32,91,-26,-45,-42),color,9,2,166)
    for sign in (1,-1):
        for j in range(13):
            p = (j+.45)/12
            _rider(c, 635-sign*(40+732*p*p-12*sin(j*18)),
                   267+76*p*p+17*cos(j*27+sign), .16+1.89*p*p, n, sign, j+sign)
    wash(c, 75, 0xe8e1df, 89)
    wash(c, 6, W, 120, -249, 257, 1770, 202)
    spray(c, 22, 668, 351, 392, 50, 346, 4, W, 197)
    mist(c, 650, 310, 655, 131, W, 132)
    if n >= 560:
        for sign in (1, -1):
            _rider(c, 644-sign*(926-109*ease(n, 558, 576)),
                   367, 3.1, n, sign, 3)


def _far_pair(c, n):
    back = 1-ease(n, 571, 577)
    with place(c, -365*back, 34*back):
        ink(c, '84 572 Q179 541 274 429 Q352 341 392 266 L548 282 '
            'Q541 355 477 381 L451 443 Q421 538 527 563 L378 572 '
            'Q335 522 313 510 Q258 529 211 576Z',
            tint(296,417,444,279, 0x847e80, PEARL, SHADOW, W), 5)
        hair(c, (307,368, 381,433, 407,434, 474,452), K, 18, 2)
        hair(c, (361,326, 404,365, 481,377, 497,417), K, 8, 2)
        hair(c, (372,431, 274,421, 270,535, 150,535), K, 7, 1)
        hair(c, (430,286, 377,387, 338,365, 128,338), K, 26, 2, 150)
        with place(c, 567, 282, .5, 39):
            herald(c, 0, 0, 1,1,5)
            mark(c, '-47 55 Q-32 41 -21 61 Q-14 88 -47 68Z')
        sleeve(c, (438,291), (401,273), (316,257), 88, EARTH)
        ink(c, "407 246 Q362 253 362 215 Q409 238 428 227Z", EARTH, 4)
        oval(c, 457, 282, 50, 46, tint(430,240,481,289, W, SHADOW))
        mark(c, "432 240 Q461 231 479 246 M435 261 Q413 296 450 318", SHADOW, 2)
        hair(c, (443,324, 529,334, 523,226, 453,239), K, 10, 2)
        ink(c, '-75 -5 L285 213 L259 259 L-96 24Z', PEARL, 5)
        line(c, [(245,271),(291,201)], 17, K)
        line(c, [(268,234),(319,262)], 16, K)
        fist(c, 316, 253, .77, -107)
    with place(c, 320*back, 14*back):
        ink(c, '826 214 Q970 260 881 379 L1024 560 L660 565 '
            'Q729 502 762 362 L775 264Z', tint(782,400,907,442, 0x514e53, SILVER, SHADOW), 5)
        hair(c, (807,397, 843,483, 921,437, 936,510), K, 9, 2)
        hair(c, (835,368, 809,388, 885,389, 914,423), K, 10, 1)
        sleeve(c, (880, 295), (873, 341), (791, 308), 83, SILVER)
        herald(c, 812,233,.48,-1,-13)
        with place(c, 716, 326, 1, -13):
            oval(c, 0, 0, 90, 152, K)
            oval(c, -7, 0, 85, 143, tint(-77,-110,89,28, SHADOW, PEARL, SILVER))
            for size in (33, 42, 68):
                oval(c, -18, 0, size, size*1.7, K, 209, 3)
            for i in range(10):
                x,y = -6+77*cos(i*.628), 132*sin(i*.628)
                oval(c, x, y, 6, 8, SHADOW)
                oval(c, x-2, y-3, 3, 3.5, PEARL)
    if n >= 576:
        hair(c, (670,267, 798,372, 559,506, 40,490), W, 52, 2, 209)
        hair(c, (656,262, 839,385, 519,509, 45,490), W, 21, 2)
        _flares(c, 707, 323, 1.8*(n-575), 1.2)


def _middle_pair(c, n):
    d = key(n, (584,447), (586,202), (588,144), (593,60), (599,0), (603,-10))
    for side in (1,-1):
        with place(c, -side*d, 23*sin(d/200)):
            with place(c, 0 if side == 1 else 1250, 0, 1, 0, side == -1):
                col = EARTH if side==1 else SILVER
                ink(c, '-74 281 Q22 98 268 234 Q385 197 355 333 '
                    'L223 478 L444 620 L-110 618Z',
                    tint(133, 151, 230, 464, SHADOW, W, col, SHADOW), 6)
                hair(c, (-23,360, 121,461, 240,451, 275,402), K, 12, 2)
                ink(c, '-68 192 Q49 117 140 194 Q169 293 80 319 '
                    'Q46 283 -59 299Z', tint(20,143,99,297, SHADOW, col, K), 4)
                for j in range(3):
                    hair(c, (-65,213+j*20, 33,158+j*14, 84,228+j*15, 120,210+j*24), K, 6, 2)
                sleeve(c, (281,293), (323,401), (403,310) if side>0 else (571,296), 122, col)
                if side == 1:
                    herald(c, 251, 186, .97, 1, 12)
                else:
                    with place(c, 251, 186, 1, 0, True):
                        herald(c, 0, 0, .97, -1, -12)
            if side > 0:
                ink(c, '-125 483 Q376 333 840 76 L1088 -79 L913 79 L836 98 '
                    'Q401 339 -118 507Z', tint(345,325,388,365, PEARL, SHADOW), 5)
                hair(c, (840,80, 787,58, 736,132, 643,78), RED, 33, 2)
                fist(c, 408, 312, .95, -38)
            else:
                ink(c, '163 -54 Q257 81 462 197 Q852 361 1352 462 L1351 484 '
                    'Q1071 448 460 212 Q264 189 163 -54Z', PEARL, 4)
                line(c, [(456,232),(490,167)], 16)
                fist(c, 681, 295, .96, -159)
                fist(c, 1254, 451, .92, -170)
    if n >= 588:
        _flares(c, 541, 243, n-587, 1.35)


def _meeting(c, n):
    _horsemen(c, min(n, 583))
    if n >= 571:
        _far_pair(c, n)
    if n >= 584:
        _middle_pair(c, n)
    wash(c, 33, 0x292329, 55 if n<603 else 109)
    if n >= 603:
        _lock(c, n)



def _mailed(c, x, y, s=1, angle=0):
    with place(c, x, y, s, angle):
        for j in range(5):
            for i in range(4-j//2):
                with place(c, i*28+10*(j%2), j*16):
                    hair(c, (1, 0, 6, 18, 22, 23, 31, 1), SHADOW, 3, 1, 215)
                    hair(c, (8, 12, 12, 17, 24, 15, 27, 10), W, 2, 1, 115)


def _white_body(c):
    ink(c, '-53 467 Q25 255 279 240 Q418 245 466 442 L393 620 L-40 673Z',
        tint(60, 536, 280, 295, SHADOW, 0x93888d, W), 5)
    ink(c, '74 310 Q154 217 266 308 Q345 319 337 418 Q281 464 231 515 '
        'Q89 464 74 310Z', tint(148, 483, 191, 336, SHADOW, PEARL, W), 4)
    _mailed(c, 128, 343, 1.35, 13)
    ink(c, '221 232 C165 244 59 284 -71 387 Q107 438 251 426 '
        'Q323 432 449 344 Q462 285 382 252Z',
        tint(-21, 432, 333, 322, SHADOW, 0xd4cdd0, W, 0xd6d2d5), 4)
    hair(c, (-36, 380, 165, 448, 352, 439, 453, 333), K, 7, 2)
    mark(c, '151 269 Q158 319 269 335 C332 343 281 398 266 367 '
         'Q263 351 281 358 M415 318 Q396 341 335 342 C307 343 314 382 344 373 '
         'Q359 357 339 353', SHADOW, 3.2)
    hair(c, (244, 262, 259, 303, 273, 316, 310, 337), SHADOW, 4, 1)
    hair(c, (48, 374, 93, 394, 177, 414, 264, 406), SHADOW, 2.4)


def _green_body(c):
    ink(c, '824 146 Q969 -154 1216 -100 L1360 6 L1315 594 L861 601 '
        'Q906 504 923 421 Q744 388 696 265Z',
        tint(885, 221, 1281, 417, W, SILVER, SHADOW, K), 6)
    ink(c, '911 433 Q985 459 1154 337 Q1249 284 1333 395 L1342 601 L832 570Z',
        tint(934, 493, 1270, 380, SILVER, 0xc3bec1, 0xb7b3b7, SHADOW), 5)
    hair(c, (1185, 336, 1232, 345, 1277, 471, 1261, 589), K, 8, 2)
    hair(c, (909, 436, 978, 449, 1049, 443, 1145, 333), K, 9, 2)
    hair(c, (984, 447, 1002, 481, 968, 521, 968, 579), SHADOW, 4)
    ink(c, '691 188 Q776 99 920 41 Q1041 -63 1148 86 Q1213 199 1037 320 '
        'Q920 458 780 387 Q702 362 691 188Z',
        tint(717, 236, 1050, 349, W, PEARL, SILVER, 0x676267), 5)
    hair(c, (810, 377, 866, 433, 990, 380, 1025, 321), K, 11, 1)
    hair(c, (935, 132, 995, 178, 896, 274, 931, 308), K, 7, 2)
    hair(c, (845, 343, 873, 339, 894, 308, 909, 316), SHADOW, 5)
    with place(c, 953, 325, 1, -26):
        oval(c, 0, 0, 74, 39, K)
        oval(c, 0, 4, 70, 35, tint(0, -25, 10, 35, W, SHADOW, SILVER))
        oval(c, 4, 5, 57, 24, tint(8, -11, -5, 21, K, 0x747074))
        hair(c, (-57, 12, -56, -41, 44, -31, 67, 1), K, 4, 1)
    ink(c, '791 337 Q756 336 683 247 L626 365 Q658 450 764 465 '
        'Q807 410 808 347Z', tint(628, 345, 811, 379, 0x74717a, SILVER, SILVER, W), 4)
    hair(c, (641, 331, 646, 442, 735, 386, 763, 443), K, 5, 2)
    hair(c, (775, 348, 796, 366, 756, 407, 763, 443), K, 5, 2)
    hair(c, (650, 394, 668, 437, 729, 429, 751, 469), W, 9, 1)
    ink(c, '963 37 Q1055 -62 1111 -53 Q1239 57 1123 181 L1033 162Z',
        tint(1006, 74, 1143, 144, W, 0x858185, K), 4)
    hair(c, (979, 89, 977, 63, 1004, 41, 1063, 20), K, 5, 2)


def _lock(c, n):
    # Unequal approaches, then a small leftward settle after the bright strike.
    left = key(n, (605,-605), (606,-393), (607,-393), (608,-116), (610,-116),
               (611,-43), (613,-43), (614,-28), (621,0), (626,4), (631,8))
    right = key(n, (603,606), (605,606), (606,443), (607,443), (608,113), (610,113),
                (611,51), (613,51), (614,27), (621,0), (631,-8))
    shake = 7*sin((n-614)*1.68)*(1-ease(n,614,631)) if n >= 614 else 0
    with place(c, left+shake, shake):
        sleeve(c, (275, 351), (566, 127), (557, 172), 154, EARTH)
        _white_body(c)
        youth(c, 369, 210, .983, -1+shake*.24)
        ink(c, '161 353 Q211 281 271 325 L374 421 L461 440 Q540 545 450 581 '
            'Q247 555 161 353Z', tint(258, 480, 373, 362, SHADOW, EARTH, PEARL), 3.7)
        ink(c, '152 370 Q210 232 319 337 L403 377 Q382 433 309 443 Q246 359 152 370Z',
            tint(316, 303, 269, 423, W, 0xc9c6c9, W, SHADOW), 3.6)
        _mailed(c, 234, 326, 1.05, 17)
        hair(c, (168, 338, 256, 283, 264, 354, 345, 363), K, 5, 2)
        ink(c, '437 250 L470 284 L86 598 L-20 599Z',
            tint(248, 349, 299, 399, 0x8c838a, W, PEARL), 4.2)
        hair(c, (443, 251, 391, 269, 224, 452, -8, 586), SHADOW, 2.6)
        ink(c, '423 224 Q431 204 450 218 L491 280 Q493 309 467 305Z', K, 3.8)
        hair(c, (421, 219, 432, 213, 453, 253, 476, 275), W, 4)
        ink(c, '471 271 L431 220 L577 111 Q607 104 615 151Z',
            tint(483, 207, 506, 238, K, 0xb8b3b7, K), 3.6)
        fist(c, 546, 178, 1.11, -30)
        fist(c, 490, 220, 1.06, -39)
        ink(c, '418 451 Q514 384 480 260 Q494 224 573 217 '
            'C547 269 609 437 505 496 Q464 516 418 451Z',
            tint(467, 374, 579, 386, 0xada7ad, W, W, 0xbbb5b9), 4)
        mark(c, '498 261 Q528 235 558 235 M486 396 Q484 438 554 437', SHADOW, 2.1)
        hair(c, (564, 263, 558, 329, 609, 429, 488, 510), K, 7, 2)
        hair(c, (489, 258, 499, 232, 532, 219, 580, 218), K, 4, 1)
    with place(c, right+shake, shake-5*ease(n,618,631)):
        sleeve(c, (694, 362), (680, 445), (476, 499), 136, SILVER)
        _green_body(c)
        elder(c, 758, 207, 1, .2*shake+2*ease(n,623,631), -7+2*shake)
        palm(c, 1099, 166, 1.44, -72, True)
        ink(c, '1054 194 Q1085 130 1035 -42 L1227 -41 Q1145 43 1139 180 '
            'Q1094 215 1054 194Z', tint(1062, 44, 1173, 90, PEARL, SHADOW, K), 6)
        hair(c, (1086, 32, 1110, 8, 1111, 19, 1139, 6), K, 5, 2)
        hair(c, (1094, 70, 1100, 55, 1114, 57, 1132, 57), K, 4, 2)
        ink(c, '12 66 Q115 336 418 458 L392 531 C139 452 42 195 12 66Z',
            tint(142, 371, 241, 254, 0x8b8589, PEARL, W), 4)
        hair(c, (29, 106, 135, 298, 210, 395, 413, 462), K, 5, 1)
        ink(c, '372 552 L409 443 Q427 414 438 448 L396 560Z', K, 4)
        hair(c, (393, 507, 405, 474, 410, 425, 429, 438), W, 3.5)
        fist(c, 479, 506, 1.27, 198)
    if 614 <= n < 631:
        _flares(c, 190, 410, n-612, 1.2)


def _flares(c, x, y, t, radius):
    alpha = 255*(1-ease(t, 3, 18))
    mist(c, x, y, 139*radius, 124*radius, 0xffc4a2, alpha*.4)
    for i in range(17):
        phi = 2.37*i
        dist = (36+i*8)*radius*(.4+.07*t)
        u, v = cos(phi), sin(phi)
        a = 1-.97*(1-phase(t, 0, 15))
        for col, size in [(0xffaf92, 4), (W, 2)]:
            blade(c, x+u*dist*a, y+v*dist*a, x+u*dist, y+v*dist+18*radius,
                  x+1.5*u*dist, y+1.5*v*dist, radius*size, col, alpha)



def _turn_white(c, n):
    if n < 636:
        head, grip, angle, far = (351,226,.97,4), (529,279), -51, (574,319)
    elif n < 638:
        head, grip, angle, far = (356,229,.98,-6), (489,349), -12, (509,426)
    elif n < 642:
        head, grip, angle, far = (268,252,.89,6), (474,420), 4, (467,499)
    else:
        head, grip, angle, far = (151,295,.98,-5), (339,482), -7, (400,313)
    at_edge = n >= 642
    with place(c, -153 if at_edge else 0, 38 if at_edge else 0):
        _white_body(c)
    sleeve(c, (head[0]-61,369), (far[0]-45,far[1]+66), far, 91, EARTH, True)
    youth(c, *head, profile=n>=638, anxious=at_edge)
    sleeve(c, (43 if at_edge else 157,420), (grip[0]-149, grip[1]+51), grip, 122, EARTH)
    with place(c, *grip, 1, angle):
        ink(c, '-22 -38 Q-38 -299 -33 -643 L-14 -735 Q31 -431 24 -38Z',
            tint(-35,0,27,0,0x8c8186,W,PEARL), 4)
        hair(c, (3,-50, 1,-278, -13,-316, -16,-676), SHADOW, 4)
        line(c, [(-41,-53),(39,-53)], 24)
        hair(c, (-41,-59, -31,-68, 26,-60, 42,-57), W, 5)
        line(c, [(0,-40),(0,135)], 32)
        fist(c, 0, 0, 1.02, 98)
    fist(c, *far, .96, 26 if at_edge else 93)


def _turn(c, n):
    grad(c, [0x656060, 0x979091, 0xd6d1ce, 0x736967])
    wash(c, 33, W, 91)
    if n < 646:
        with place(c, 0, 174):
            _horsemen(c, 583)
            wash(c, 33, W, 129)
        if n >= 636:
            ink(c, '1015 340 C774 107 394 272 355 61 C352 -33 493 -111 602 -150 '
                'L1320 -162 L1307 310 Q1097 154 1015 340Z',
                tint(604,-79,607,228,0xc5bfc2,W,W,0xafa8aa), 5)
            hair(c, (362,78, 409,243, 775,121, 977,293), K, 15, 2)
        _turn_white(c, n)
    if n < 638:
        with place(c, 65 if n >= 636 else 0, 0):
            _green_body(c)
            elder(c, 804, 191, .91, 4, 28)
            palm(c, 1095, 164, 1.43, -67, True)
            ink(c, '1053 169 Q1080 120 1064 -25 L1195 -42 Q1149 105 1126 185Z',
                tint(1087,54,1151,66, W, SHADOW), 3)
            sleeve(c, (790,313), (704,380), (513,482), 152, SILVER)
            fist(c, 502, 495, 1.41, 159)
            ink(c, '528 498 Q355 465 -80 446 L-91 614 Q274 584 528 498Z',
                tint(268,452,291,532,SHADOW,PEARL), 8)
        if n >= 636:
            ink(c, '-35 570 Q788 365 1334 78 L1334 655 L-65 643Z',
                tint(647,300,738,564,SHADOW,W,W), 4)
            loaded(c, [(-84,585,3),(314,474,11),(797,316,19),(1174,142,29),(1383,46,44)],
                   K, 242, 52, 14)
            hair(c, (29,583, 534,422, 795,479, 1462,232), W, 180, 2)
    elif n < 646:
        if n < 642:
            x,y,s = 943, 184, .66
        else:
            x,y,s = 678, 176, .93
        with place(c, x, y, s):
            ink(c, '-10 18 C165 -4 362 201 144 364 Q336 565 411 728 L-118 741 '
                'L-49 382 Q-188 192 -10 18Z', tint(-60,128,151,545,W,SILVER,SHADOW,W), 6)
            hair(c, (-62,347, 38,357, 105,341, 178,306), K, 13, 2)
            ink(c, '-176 220 Q-137 477 230 346 L360 55 L211 5Z',
                tint(119,138,224,333, SILVER, PEARL, SHADOW), 4)
            ink(c, '-112 325 C-312 252 -221 30 -100 34 Q-48 79 52 114 Q-54 141 -112 325Z',
                tint(-173,95,-7,265,SILVER,SILVER,W), 9)
            hair(c, (-101,291, -289,199, -169,67, -116,69), K, 11, 2)
            sleeve(c, (236,139), (254,35), (304,18), 123,SILVER)
            fist(c, 302, 21, 1.17, 110)
            elder(c, 0, 0, 1, 10, -13)
            with place(c, 367, 54, 1, 27 if n<642 else 45):
                ink(c, '-10 -229 Q16 -363 226 -466 Q60 -303 14 -213 '
                    'L14 37 L-17 37Z', W, 4)
                line(c, [(0,-60),(0,118)], 34)
                line(c, [(-36,-49),(36,-49)], 22)
                fist(c, 0,0,1.14,79)
            sleeve(c, (-36,262), (154,244), (367,54), 159, SILVER, True)
            fist(c, 366, 58, 1.11, 113)
    elif n < 651:
        if n < 648:
            ink(c, '367 290 C581 47 818 210 1366 -50 L1340 485Z', W, 6)
            with place(c, -399, -125, 1.14):
                _green_body(c)
                ink(c, '968 435 L1302 403 L1420 852 L743 884Z', PEARL, 3)
                elder(c, 695, 230, 1.12, -6, 2)
                sleeve(c, (498,376), (481,527), (1120,304), 150, SILVER)
                ink(c, '448 506 L423 268 L615 296 L524 500Z',
                    tint(433,300,583,443,SHADOW,SILVER,SHADOW), 6)
                hair(c,(434,282,472,309,565,287,591,343),K,10,2)
                fist(c, 1125,317, 1.56, 58)
        else:
            with place(c, -183, -6):
                _turn_white(c, n)
            sleeve(c, (618,257), (957,183), (1222,176), 284,SILVER)
            ink(c, '284 592 Q346 94 668 104 L1392 619Z', SILVER, 5)
            sleeve(c, (472,249), (381,179), (214,389), 109, SILVER)
            elder(c, 434, 193, 1.02, 1, 36, True)
            fist(c, 230,405,1.03,112)
            ink(c, '214 369 Q609 612 1397 34 L1420 245 Q741 747 214 369Z', W, 10)
            _flares(c, 185, 414, 3+n-648, 1.57)
    else:
        _reverse(c, n)


def _reverse(c, n):
    spray(c, 203, 716, 273, 488, 123, 122, 3.5, W, 176)
    if n >= 661:
        _rise(c, n)
        return
    # The near arm and the plume unwind at different rates as the cloak overtakes them.
    if 653 <= n < 656:
        hair(c, (1159,102, 763,123, 271,240, 113,430), W, 26, 2, 185)
    with place(c, -369 if n<653 else 0, -61 if n<653 else 0, 1.31 if n<653 else 1):
        ink(c, '809 164 Q1001 159 989 645 L709 672 L822 377Z', SILVER, 5)
        sleeve(c, (857, 207), (912, 209), (1007, 194), 95, SILVER)
        ink(c, '1005 190 Q1140 144 1205 101 Q1151 178 1006 207Z', PEARL, 3)
        fist(c, 1008, 194, .48, 79)
        if n < 653:
            hem = '828 196 C1045 300 1280 71 1430 -140 L1432 341 Q1071 731 809 242Z'
        elif n < 656:
            hem = '828 196 C953 164 965 302 994 614 L425 621 Q1008 342 828 196Z'
        elif n < 659:
            hem = ('828 196 C1184 190 927 407 836 638 L-40 633 L-30 500 '
                   'C289 438 926 609 828 196Z')
        else:
            hem = ('828 196 C1085 215 1082 388 1026 605 Q709 669 392 536 '
                   'C161 425 -33 505 -65 390 C175 397 917 714 828 196Z')
        ink(c, hem, tint(825,212,934,552, 0x6e6769,W,W,0xb1a9a8), 5)
        hair(c, (872,202, 1090,253, 916,425, 926,616), SHADOW, 8, 2, 68)
        elder(c, 757, 186, .62, 14, 12 if n>=659 else -41, True)
        if n < 659:
            hair(c, (794,67, 810,3, 969,72, 669,98), K, 40, 2)
            hair(c, (801,73, 812,49, 847,40, 855,80), SHADOW, 3, 2)
            hair(c, (776,73, 809,56, 806,43, 860,61), K, 15, 1)
        ink(c, '785 107 C803 58 871 108 864 154 L904 229 Q829 277 792 240Z',
            tint(786, 154,873,122,W, 0x8d888c,SHADOW), 3)
        hair(c, (791,212, 834,214, 854,192, 874,196), K, 4, 2)
        if n<653:
            ink(c, '771 131 Q798 268 724 225 Q717 148 771 131Z', PEARL, 2)
        target = (534,341) if n < 659 else (585,244)
        sleeve(c, (762,286), (702,348), target, 119, SILVER)
        if n < 659:
            palm(c, *target, .75, 5, True)
        else:
            fist(c, *target, .68, -33)
        ink(c, '646 310 L736 220 Q842 195 830 331 Q740 278 646 310Z',
            tint(683,229,813,306,W,SILVER,SHADOW), 4)
        hair(c, (646,309, 710,269, 819,302, 831,334), K, 15, 2)
        hair(c, (677,291, 707,252, 780,267, 818,292), K, 5, 1)
    if n < 653:
        ink(c, '-100 617 Q70 289 606 192 Q65 387 573 590Z', W, 2)
        _flares(c, 91, 435, 5, 2.2)
    elif n < 656:
        _flares(c, 91, 435, 10, 1.4)
    else:
        hair(c, (1002,159, 1095,115, 1178,132, 1232,47), W, 3, 1, 188)



def _medallion(c, x, y, size, turn):
    with place(c, x, y, size, turn):
        oval(c, 0, 0, 32, 21, K)
        oval(c, 0, -2, 30, 18, PEARL)
        oval(c, 0, -3, 23, 15, tint(0,-16,6,9,SHADOW, SILVER))
        hair(c, (-29,-1, -21,-34, 21,-24, 35,-2), K, 3, 2)


def _rise(c, n):
    if n < 663:
        ink(c, '757 243 C1071 5 1438 302 940 728 L725 690 '
            'Q1036 489 709 273Z', tint(789,180,1144,449,K,SHADOW), 7)
        ink(c, '289 283 Q626 51 1442 89 L1442 248 Q734 127 289 283Z', W, 0)
        hair(c, (325,271, 457,159, 766,105, 988,103), K, 8, 2)
        ink(c, '703 250 Q805 163 885 293 Q958 349 813 488 L800 629 L582 603 '
            'Q673 478 612 398 Q588 277 703 250Z', tint(599,309,862,477,W,SILVER,SHADOW), 5)
        _medallion(c, 710, 353, 1.71, -55)
        sleeve(c, (616,288), (520,321), (385,265), 102,SILVER)
        fist(c, 385,265,.79,-134)
        elder(c, 710, 203, .6, 11, 20)
        sleeve(c, (858,238), (829,181), (679,103), 132,SILVER, True)
        palm(c, 679,103,.73,17,True)
        ink(c, '-49 335 Q260 205 861 631 L-62 656Z',
            tint(50,337,494,473, K,SHADOW,W), 7)
        hair(c, (-44,354, 201,187, 614,502, 803,621), K, 21, 2)
        return
    if n < 666:
        x,y,s = 657,221,2.45
    elif n < 668:
        x,y,s = 695,173,1.49
    else:
        x,y,s = 744, 146, 1
    with place(c, x, y, s):
        with place(c, -744, -146):
            _upright(c,n)


def _streamer(c, n, x, y, low):
    """Keep the collar fixed as opposing waves run out to the free edge."""
    settle = ease(n, 745, 776)
    f = n*.36
    a, b = 37*sin(f), 74*sin(f-1.7)
    if low:
        a = a*(1-settle)-16+137*settle
        b = b*(1-settle)-32+275*settle
    with place(c, x, y, .95-.29*settle if low else 1):
        start = 74 if low else 116
        edge = 281+27*sin(f*.74)
        path = (f'-14 28 C80 {a-61} 220 {b-94} {edge} {b} '
                f'C214 {b-83-54*sin(f)} 188 {b+113+64*sin(f)} 104 {a+start} Q35 {a+start-32} -39 {start}Z')
        ink(c, path, tint(145,b-54,138,b+92, 0x322d34,SHADOW) if n<668 else
            tint(70,a+start,151,b-36, 0x78737b, PEARL,W), 2.7)
        hair(c, (-14,28, 80,a-61, 220,b-94, edge,b), K, 7, 2)
        hair(c, (47,57, 115,a+66, 189,b-55, edge-18,b-21), SHADOW, 3, 1)
        hair(c, (29,69, 74,a+9, 105,a+82, 138,b+63), SHADOW, 2, 1)


def _upright(c,n):
    anticipate = ease(n, 676, 695)
    bend = ease(n, 704, 710)
    _streamer(c, n, 756,136,False)
    if n >= 663:
        ink(c, '750 365 L820 357 L850 484 L886 502 L873 513 L801 509 '
            'L781 425Z', tint(765,439,862,418,SHADOW, PEARL, SILVER),3.7)
        ink(c, '693 225 Q794 235 820 341 Q876 405 838 426 Q739 399 714 360 '
            'L653 415 L566 386 Q636 325 647 277Z',
            tint(658,257,731,410, W,PEARL,0x91898c),3.8)
        hair(c,(740,370, 753,403, 795,379, 846,429), K, 7, 2)
        mark(c, '708 323 L716 368 M614 325 Q719 406 701 391 M744 340 Q777 325 804 319', K,3)
        ink(c, '665 233 Q764 217 814 323 Q768 319 719 358 L614 315Z',
            tint(642,254,758,349, W,PEARL,SILVER), 3)
    with place(c, 748,244, 1, 4-7*anticipate-17*bend):
        with place(c, -748,-244):
            swing = 68*cos(n*.29)+65*bend
            ink(c, f'676 225 Q690 288 {644+swing} 393 Q719 363 {732+swing} 378 '
                'Q727 278 736 223Z', tint(693,230,743,396, W,PEARL,SHADOW),3)
            sleeve(c, (694,157),(665,66),(740,55-15*anticipate),73,SILVER,True)
            elder(c, 748,133,.385,16-7*anticipate,22)
            ink(c, '646 224 Q635 139 730 143 Q793 163 810 113 '
                'Q822 183 756 254 Q698 229 646 224Z',tint(635,212,807,138,W,SILVER,SHADOW),4.6)
            ink(c, '643 209 Q695 170 770 228 L760 257 Q713 225 653 238Z',
                tint(689,193,685,249,SHADOW,PEARL,W),3.6)
            _medallion(c,717,165,.76,-20)
            elder(c, 748,126,.373,16-7*anticipate,22)
            target = (740,55-15*anticipate)
            with place(c, *target, 1, 8*anticipate):
                ink(c, '0 0 Q-117 83 -165 212 Q-121 154 14 4Z',
                    tint(-84,106,-56,133,SHADOW,W,PEARL),3.7)
                hair(c,(0,0,-48,57,-131,118,-165,212),K,6,2)
                line(c,[(-39,6),(-14,32)],14,K)
            fist(c, target[0]-16, target[1]+10,.435,51)
            sleeve(c,(798,170),(813,76),target,61,SILVER,True)
            fist(c,*target,.417,41)


def _mist_field(c,n):
    grad(c,[0x443f40,0x77716e,0xb5b0ac,0xf2eeeb,0x8f8887])
    wash(c,25,W,189,-210+1.1*(n-646),46,1560,490)
    wash(c,62,K,113,-264, -275,2012,524)
    wash(c,12,W,151,91, 147,1534,411)
    spray(c,33,600,182,494,93,102,2,W,143)
    if n<668:
        return
    birth = ease(n,725,788)
    mist(c,1240,441,302,268,K,143*birth)
    mist(c,151,431,541,269,W,81)
    for j in range(4):
        t = n*.05+j
        x,y = 1133+81*cos(t),445-83*j
        mist(c,x,y,99+27*j,113,W,96)
    wash(c,62,K,76*birth,-204,123,1642,561)
    for i in range(9):
        x,y = 85+i*146,466+29*sin(i*3.8)
        hair(c,(x,y, x+46,y-46, x+77,y-83, x+19,y-84), RED,16,2,74)
        hair(c,(x+42,y-37, x+38,y-57, x+72,y-87, x+40,y-77), EARTH,9,2,123)
        mist(c,x,y,170,121,W,109)
    wash(c,62,K,99,-192,107,1642,364)
    for i in range(16):
        x = 974+173*cos(11*i)-34*sin(.02*n+i)
        y = 337+123*sin(i*4.5)
        mist(c,x,y,112,114,W,89)
    wash(c,62,K,102*birth,603,115,889,576)


def _ground(c,n):
    mark(c, '-1010 467 Q319 478 1093 465 L1991 437 L2061 1062 L-1143 1144Z',
         tint(563,454,581,762, 0xbcb6b2, SHADOW, K),a=187)
    wash(c,62,K,152,-843,437,2750,431)
    wash(c,12,W,124,-895,384,3125,288)
    loaded(c,[(177,537,3),(198,431,9),(219,298,11),(239,193,6),(245,144,2)],
           K,243,29,11)
    hair(c,(198,242,213,205,246,225,268,196),K,19,2)
    spray(c,52,224,271,14,84,113,5)
    spray(c,21,188,522,64,18,108,4)
    hair(c,(939,423,960,446,993,481,1009,513),SHADOW,16,2,191)
    for j in range(3):
        x = -357+j*792
        hair(c,(x,531,x+114,582,x+102,528,x+257,565), RED,21,2,74)
    mist(c,177,479,261,186,W,144)
    for x,y in ((176,465), (1013,487), (61,502), (1152,477)):
        for j in range(6):
            u = x+49*sin(j*93+x)
            hair(c,(u,y,u-83+31*j,y-31,u+32,y-45,u-55+20*j,y-74+42*cos(x+j)),SHADOW, 26,1,55)
        spray(c,19,x,y-8,81,32,58,4,SHADOW,105)
    mist(c,628,519,511,54,K,141)
    hair(c,(464,515,547,524,747,515,885,507),K,23,2,91)


def _fallen(c, n):
    # Parallax reveals discarded helmets and two silhouettes below the action.
    for x, y, angle, side in [(-147,586,-8,1), (1546,551,2,-1)]:
        with place(c, x, y, 1, angle, side < 0):
            ink(c, '-353 8 Q-81 -118 111 -7 L443 141 L-333 168Z',
                tint(-80,32,132,111,SHADOW,K,0x241f23),9)
            oval(c,64,-13,99,77,tint(89,-72,147,64,SHADOW,K))
            oval(c,64,-13,99,77,K,222,6)
            _mailed(c,36,-76,1.4,23)
            hair(c,(-83,-46,-17,-116,77,4,119,117),K,47,2)
            spray(c,64,119,-64,181,37,219,5,K,159)
    with place(c,945,658,.68,92):
        youth(c,0,0,1)
        mist(c,4,-14,346,328,K,213)
    for i in range(13):
        y = 684+46*sin(i)
        x = 215+i*117+40*sin(i*11)
        r = 87+47*sin(i*3.42+n*.21)
        hair(c, (x,y,x-89*cos(i),y-r*.72,x+92,y-r,x+28,y-r),0xd0714b,23,2,120)


def _spirit(c, n):
    if n < 742:
        return
    born = ease(n,742,779)
    for j in range(11):
        x,y = 677+21*sin(j*3.57),229+25*cos(46*j)
        swing = 47*sin(j*.31+(n-744)*.31)
        hair(c, (x,y,586+swing,137-218*born,947-swing,277-159*born,
                 851+149*cos(j*.62),220-488*born), SHADOW, 16, 2, 66*born)
        hair(c, (544,230,492,146-born*8,660+swing,128-born*127,695,137-born*290),
             SHADOW,6,1,31*born)


def _kneel(c,n):
    drop = 1-ease(n,711,717)
    bow = ease(n,762,778)
    _streamer(c, n, 683,196,True)
    line(c,[(666,286),(749,199)], 12,SHADOW)
    line(c,[(702,224),(729,250)], 9,K)
    ink(c, '648 324 Q796 307 828 455 Q788 527 725 477 L560 416 L547 377Z',
        tint(609,316,736,472, W, PEARL, 0xc0babc),3.8)
    hem = 48*sin(n*.28)*(1-bow)
    ink(c, f'650 334 Q763 324 {803+hem} 414 C819 389 851 441 837 459 '
        'Q797 421 668 446Z',tint(736,326,756,448, W,SILVER,0x817981),3)
    hair(c,(678,366,697,378,677,412,690,440),SHADOW,4,1)
    with place(c, 674,346,1, -16*bow):
        with place(c, -674,-346):
            ink(c, '585 243 Q699 175 726 309 C759 411 595 372 561 302Z',
                tint(633,248,700,351,W,SILVER,SHADOW),4.6)
            mark(c,'596 327 Q676 393 730 328 Q690 416 596 327',PEARL)
            hair(c,(602,327,636,368,722,368,735,320),K,3.6,2)
            _medallion(c,618,340,.76,24)
    grip = (550+9*drop, 282+13*bow-24*drop)
    with place(c, *grip, 1, 12*drop):
        ink(c,'-9 0 Q-58 100 -4 202 Q-22 107 21 0Z',
            tint(-35,80,9,87, SHADOW,W),3)
        line(c,[(-4,25),(7,-29)],18,K)
        line(c,[(-22,28),(11,34)],13,K)
    elbow = (534-22*drop, 318-32*drop)
    sleeve(c,(602,278),elbow,grip,71,SILVER,True)
    fist(c,grip[0]-3,grip[1]-14,.452,108)
    elder(c, 600+10*drop-22*bow, 256-27*drop+57*bow,.427, 15-44*bow,
          14*sin(n*.2),bow>.5, 10*bow)
    near = (671-27*bow,312+28*bow-18*drop)
    sleeve(c,(676,263),near,grip,76,SILVER)
    fist(c,grip[0]-3,grip[1]-14,.452,108)
    with place(c, *near, 1, 3+19*bow):
        ink(c, '-31 -29 C-11 -81 30 -61 46 -22 Q6 -43 -31 -16Z',
            tint(14,-53,6,-22,W,PEARL,SILVER),3.3)
        hair(c,(-31,-16,1,-39,33,-31,46,-17),K,5,1)
    fist(c,grip[0]-4,grip[1]+7,.404,102)


def _down_pose(n):
    """Rise onto the elbow before the hand comes up. Release in reverse order."""
    lift = ease(n,669,694)
    drop = ease(n,747,768)
    x = 425+55*lift-109*drop
    y = 335-32*lift+151*drop
    return x, y, drop


def _down(c,n):
    x,y,drop = _down_pose(n)
    ink(c,'666 481 Q655 444 676 414 L766 406 L824 491 Q856 482 857 463 '
        'L870 480 L830 519 Q794 489 666 481Z',tint(757,421,815,506,PEARL,SHADOW,K),3.6)
    ink(c,'507 475 Q590 292 627 425 L668 474 L552 492Z',
        tint(577,386,627,438,W,0xaba4a8,K),3)
    mark(c,'579 407 L613 421 M570 428 L598 444 M601 399 L577 444 M587 401 L569 435',
         SHADOW,1.6)
    ink(c,'626 452 C679 429 746 338 792 474 Q801 488 768 493Z',
        tint(658,421,747,452,PEARL,0xaf7a74,EARTH),3.8)
    ink(c,'547 449 Q613 472 694 416 Q750 415 778 501 '
        'Q733 497 651 513 Q602 524 547 510Z',tint(672,433,693,514,PEARL,SILVER,SHADOW),3.5)
    mark(c,'631 454 L683 487 M659 447 L708 469 M687 431 L728 451 M620 472 L691 447 '
         'M655 484 L726 460 M685 452 L719 436',SHADOW,1.6)
    ink(c,'535 468 Q633 440 648 500 Q631 541 536 506Z',PEARL,2.7)
    reach = ease(n,678,704)
    fall = ease(n,745,756)
    target = (465+106*reach+7*fall,492-169*reach+140*fall)
    elbow = (358+177*reach,489-101*reach+44*fall+38*drop)
    sleeve(c, (x+24,396+71*drop), elbow, target, 57, EARTH, True)
    if n >= 678:
        palm(c, *target, .51, -88*reach+108*fall)
    with place(c,572,474,1,-53*drop):
        ink(c,'-114 -138 Q-92 -193 -50 -120 L32 -24 '
            'Q7 7 -31 22 C-100 -6 -154 -92 -114 -138Z',
            tint(-77,-122,-23,0,SILVER, W),3)
        ink(c,'-139 -117 C-156 -49 -93 13 -31 -70 L-18 -113 Q-53 -170 -139 -117Z',
            tint(-128,-118,-41,-31,PEARL,SHADOW,W),3)
        mark(c,'-125 -115 Q-112 -75 -53 -129 M-90 -62 Q-80 -81 -58 -96',SHADOW,1.8)
    if n < 753:
        with place(c,x,y,1,-17+17*ease(n,668,702)-23*drop):
            ink(c,'-25 35 L-20 67 Q-4 71 44 47 L29 21Z',W,2)
            ink(c,'-13 -69 C-12 -38 -91 -9 -35 35 Q-52 46 -59 28 Q-50 61 -30 47 '
                'Q0 59 23 41 Q46 75 69 12 Q44 38 56 3 Q69 -34 -13 -69Z',
                tint(-30,-27,-4,55,W,0xb9b4b7,0x827a7f),2.8)
            hair(c,(-16,-29,-48,-11,-35,31,-20,44),K,7,2)
            hair(c,(-15,-28,14,-27,33,-13,28,28),K,4,2)
            mark(c,'-13 -64 Q-9 -84 -19 -88 Q-23 -64 -5 -76',K,1.8)
        shoulder = (x+59,y+81-45*drop)
    else:
        youth(c, x+3,y-9,.405,-44-43*drop,True,True)
        shoulder = (x+61,y+81-73*drop)
    sleeve(c, shoulder, (552,490), (647,504), 63, EARTH)
    with place(c,*shoulder,.99,-8-47*drop):
        ink(c,'-5 -17 C-51 12 -45 77 -32 95 Q7 125 47 73 C35 19 25 -44 -5 -17Z',
            tint(-23,8,32,102,SILVER,W,0xa59b9e),3)
        _mailed(c,-19,8,.58,-8)
        _mailed(c,-27,47,.57,0)
        hair(c,(-51,31,-19,-59,8,-32,32,-7),K,7,2)
    fist(c,654,507,.38,-17)
    mist(c,386,398,336,260,W,155-87*ease(n,669,716)+115*drop)


def _last(c,n):
    _mist_field(c,n)
    if n < 668:
        _rise(c,n)
        return
    widen = ease(n,698,810)
    s = 1.06-.596*widen
    with place(c, 618+14*widen, 306+43*widen, s):
        with place(c, -620,-308):
            _ground(c,n)
            if n<711:
                _rise(c,n)
            else:
                _spirit(c,n)
                _kneel(c,n)
            _down(c,n)
            _fallen(c,n)
    mist(c,182,327,342,286,W,86*(1-widen))
    wash(c,62,K,17+38*widen)


def combat(c,n):
    if n < 558:
        _stampede(c,n)
    elif n < 632:
        _meeting(c,n)
    elif n < 666:
        _turn(c,n)
    else:
        _last(c,n)
