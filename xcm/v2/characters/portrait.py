"""Nian's human head. Angles turn the skull, pitch lowers the features."""

from math import sin
from xcm.engine.brush import place, ease
from .strokes import K, W, RED, hair, mark, mix, oval, path, wash

IRIS_X = 47
IRIS_R = 11.2


def _eye(c, blink, gaze, look, fierce, brow, focus, side, shade):
    # From the tear duct to the temple. Both lids meet on the same curved seam.
    shut = blink
    inner = 10 - 2*shut + 4*fierce
    upper = -18 + 24*shut + 13*fierce*(1-shut)
    corner = -31 + 10*shut
    lower = 19 - 10*shut - 4*fierce*(1-shut)
    a = -18 + 27*shut + 11*fierce*(1-shut)
    b = -10 + 20*shut + 6*fierce*(1-shut)
    top = (f"23 {inner} C40 {upper} 50 {a} 67 {a} "
           f"Q85 {a} 94 {corner}")
    outline = top + f" C87 {lower} 53 {lower} 23 {inner}Z"
    if shut < .999:
        mark(c, outline, mix(W, 0xD3CDD0, shade))
        c.save()
        c.clipPath(path(outline), doAntiAlias=True)
        x = IRIS_X + (3 if side > 0 else 0) + gaze*14 - focus*6
        y = look*9
        r = IRIS_R - fierce*1.3
        oval(c, x, y, r, r, wash(x, y-r, x+2, y+r, 0x635F67, 0x918D91, 0x797478))
        for i, arc in enumerate((
                (-.95,.4,-1.28,-.23,-.57,-1.3,.12,-.92),
                (.74,-.68,1.33,.02,.85,.84,.27,.96),
                (-.83,-.47,-1.36,.25,-.66,1.14,.13,.97))):
            with place(c, x, y, r):
                hair(c, arc, K, .16 if i else .1, 2)
        oval(c, x, y, r, r, K, 185, w=.74)
        oval(c, x, y, 3.5+fierce, 3.9+fierce, K)
        oval(c, x-1.8*side, y-2.7, .72, .86, W, 155)
        c.restore()
        hair(c, (93,corner,87,12,64,21,39,14), K, 3.2, 1, 255*(1-shut))
        mark(c, f"94 {corner} Q95 2 74 14 Q89 5 91 -18Z", RED, a=235*(1-shut))
    # The red paint follows the crease, even when the white disappears.
    if shut < .999:
        mark(c, f"28 {b+2} C41 {a-22} 78 {a-2} 96 {corner-4} "
             f"Q78 {a+7} 61 {a+2} Q42 {a-2} 28 {b+2}", RED, a=255*(1-shut))
        mark(c, top + f" L101 {corner-8} C85 {a+15} 49 {a-10} 25 {inner} "
             f"L21 {inner+1}Z", K, a=255*(1-shut))
        hair(c,(27,b+2,38,a-9,49,a-13,58,a-13),K,2.1,1,255*(1-shut))
        hair(c,(88,corner+7,74,a+6,44,a-7,23,inner),K,6.8,1,255*(1-shut))
    if shut:
        mark(c, "22 11 C52 -3 58 17 95 -19 Q82 21 22 11",RED,a=255*shut)
        mark(c, "20 12 C43 3 66 23 95 -20 Q85 11 62 13 Q49 15 20 12",K,a=255*shut)
        hair(c,(23,6,29,-8,37,-11,46,-15),K,1.7,1,220*shut)
        hair(c,(26,10,55,7,74,18,99,-25),K,2,1,255*shut)
    with place(c, 13, -19 - 11*brow + fierce*10, 1, 12*brow + 2*fierce):
        mark(c, "0 0 C7 -18 39 -32 74 -40 C48 -32 10 6 0 0")
        hair(c, (3,-3,24,-23,44,-31,78,-41), K, 2.8, 2)
        hair(c, (3,-2,30,-8,34,-30,58,-33), K, 1.2, 1)


def _ear(c, t, side, wind, skin, length):
    with place(c, flip=side < 0):
        c.translate(-28*(1-length),0)
        c.scale(length, 1)
        mark(c, "80 17 Q109 -19 158 -36 C134 -10 137 30 84 50Z", skin)
        hair(c, (92,3,115,-24,132,-24,161,-38), K, 3.9, 2)
        hair(c, (154,-32,136,-10,137,31,82,50), K, 2.2, 1)
        mark(c, "105 19 Q111 6 143 -23 Q128 -14 116 2 Q134 -1 111 23 Q127 0 115 6Z")
        with place(c, 94, 43, 1, 8+side*4*sin(3*t)-32*wind):
            hair(c, (0,-4,-6,14,-3,25,0,49), 0x39333C, 1.5)
            oval(c, 0, 50, 10.6, 11, 0x9B2531)
            oval(c, -1, 48, 8.4, 8.8, RED, 120)


def _mouth(c, mouth, smile, shade):
    # Keep a broken ink seam as she exhales. The two corners lead the smile.
    with place(c, 0, 0, 1+smile*.42):
        y = 1-4*smile
        if mouth > .02:
            c.save()
            c.scale(1, mouth)
            mark(c, "-19 1 Q-14 -7 5 -5 Q20 -4 18 4 L-17 4Z", mix(W,0xD8D3D4,shade))
            mark(c, "-18 5 Q-25 -2 -3 -6 Q-26 2 -6 4 M17 5 Q24 -2 4 -6 Q24 3 6 3")
            hair(c, (-17,4,-8,3,12,4,18,4), K, 2)
            c.restore()
        for side in (-1, 1):
            with place(c, flip=side<0):
                hair(c, (19,y,17,y+1,9,1,0,1), K, 2.6, 1, 255*(1-mouth))
                oval(c, 18, y-.5, 1.4, 1.8, K, 255*smile)


def face(c, t, *, blink=0, gaze=0, look=0, glow=0, scars=0, smile=0, fierce=0,
         mouth=0, wind=0, yaw=0, pitch=0, brow=0, focus=0, shade=0):
    """Yaw ranges from left profile (-1) to right profile (1)."""
    if yaw < 0:
        gaze = -gaze
    with place(c, flip=yaw < 0):
        turn = abs(yaw)
        profile = ease((turn-.48)/.49)
        rim = mix(0x08070C, 0xFDF6D6, glow)
        sheen = mix(0x514F57, 0xF6ADDB, glow)
        skin = wash(0,-112,0,103,mix(W,0xD7CDD0,shade),mix(0xF2E4E0,0xABA0A3,shade),
                    mix(0xF9EEEB,0xC9BFC0,shade),mix(W,0xD6D1D4,shade))
        oval(c, 0,-58,148,143,rim)
        if turn < .7:
            _ear(c, t, 1, wind, skin, 1-.75*turn)
        if turn < .38:
            _ear(c, t, -1, wind, skin, 1-.53*turn)
        chin = turn*71
        bridge = turn*91
        tip = 12*profile
        part = 54*turn
        bottom = 126-9*pitch
        # A receding cheek and projecting nose replace the far half of the face.
        outline = (f"{part} -136 Q{116+16*turn} -78 {100+7*turn} 6 "
                   f"L{98+12*turn+tip} 43 L{92+11*turn} 48 "
                   f"Q{81+18*turn} 91 {chin+20} {bottom-10} "
                   f"Q{chin} {bottom+10} {chin-24} {bottom-10} "
                   f"C{chin-64} 87 -83 68 -99 2 Q-116 -63 {part} -136Z")
        mark(c, outline, skin)
        for side in (-1, 1):
            with place(c, flip=side<0):
                if side < 0 or turn < .55:
                    hair(c,(91,29,79,65,72,71,37+side*chin,101),K,3.3,2)
        if turn >= .55:
            hair(c,(107,4,104,26,116,39,110+tip,43),K,2.3,1,255*profile)
            mark(c, f"{98+12*turn+tip} 43 L{92+11*turn} 48 Q{81+18*turn} 91 "
                 f"{chin+20} {bottom-10}", K, 2.1)
        with place(c, chin, bottom):
            mark(c,"-31 -17 Q0 5 31 -17 Q12 2 0 2 Q-8 3 -31 -17")
        with place(c, bridge, 0):
            mark(c, "-7 41 Q-13 44 -2 55 Q-6 43 -7 41", K, a=255*(1-profile))
            hair(c, (-10,-17,-6,-14,-5,-4,-5,6), K, 2.1, 1)
            if fierce:
                hair(c, (12,-19,9,-17,5,-3,4,4), K, 2.4, 1, 255*fierce)
        if profile:
            hair(c,(107,0,121,-41,123,-85,55,-134),rim,27,2,255*profile)
            hair(c,(105,-69,125,26,70,44,69,63),rim,4.7,1,255*profile)
        with place(c, 80*turn, 8*pitch):
            c.scale(1-.43*turn,1-.08*pitch)
            mark(c,"0 -90 C18 -76 6 -70 0 -18 C-4 -61 -19 -75 0 -90",
                 wash(0,-90,0,-18,0xDE7969,RED,0xCD4346))
            hair(c, (-3,-86,-14,-76,-3,-51,0,-15), RED, 5, 2, 90)
        if scars and turn < .52:
            mark(c,"-91 49 Q-79 40 -49 29 M-87 53 L-66 37 M57 30 L87 21 "
                 "M63 34 L77 32 M69 42 L84 47 M30 90 L37 94 M37 88 L43 91",
                 0x44363A,1.2,172*scars)
        with place(c, chin*1.24, 78-6*pitch):
            c.scale(1-.54*turn,1)
            _mouth(c,mouth,smile,shade)
        for side in (-1,1):
            factor = 1 - (.15*turn if side<0 else .56*turn+.44*profile)
            if factor > .05:
                with place(c,bridge,0,flip=side<0):
                    c.scale(factor,1)
                    _eye(c,blink,gaze*side*(1-.59*turn),look,fierce,brow,focus,side,shade)
        if turn:
            hair(c,(-94,-40,-63,-44,-56,16,-48,47),rim,40*turn,2)
            hair(c,(-97,-35,-129,-49,-153,-4,-140,51),rim,67*turn,2)
        # The hairline follows the skull. The long, loose tress crosses the ear.
        with place(c,part,-134):
            mark(c,"-2 -3 C-72 61 -119 53 -98 131 Q-153 52 -111 12 "
                 "Q-52 -63 3 -33 Q72 -55 122 22 L132 110 Q89 57 -2 -3",rim)
            hair(c,(-104,104,-139,42,-23,-23,0,-1),sheen,25,2,120)
            hair(c,(-92,63,-31,30,-2,16,0,0),sheen,7,1,160)
            hair(c,(0,0,-23,67,-170,98,-98+13*sin(3*t),244-64*wind),rim,4,2)
            hair(c,(-126,150,-146,204,-101,250,-87,246-41*wind),sheen,4,2,180)
            hair(c,(-125,152,-135,186,-120,229,-90,246-41*wind),W,1.6,2,116)
            hair(c,(-20,-4,-73,-47,-129,34,-110,84),sheen,14,2,148)
            hair(c,(-7,-14,-79,24,-117,-29,-120,58),sheen,9,2,170)
            hair(c,(-3,3,-13,39,-46,59,-57,71),rim,2.7,2)
            hair(c,(6,5,48,43,21+19*wind,88,4+14*wind,111),rim,4,2,245-160*glow)
            hair(c,(4,-2,106-35*turn,33,139-28*turn,134,55-17*turn,180),rim,8,2)
            hair(c,(35,9,86,41,122,95,98,129),W,4.3,2,145)
            hair(c,(0,-25,23,-68,63,-8,79,0),sheen,6,2)
        if turn >= .38:
            # In profile the near ear overlaps the cheek and sideburn.
            with place(c, 85*turn, -4*turn, 1, 7*turn):
                _ear(c, t, -1, wind, skin, 1)
