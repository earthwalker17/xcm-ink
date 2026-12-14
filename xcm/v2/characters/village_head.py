"""Nian at arm's length. Project landmarks around the neck, then ink in depth order."""

from dataclasses import dataclass
from math import cos, radians, sin

from xcm.engine.brush import ease, place
from .strokes import K, RED, W, hair, mark, oval, path, wash

INK = 0x08070C
SILVER = 0x86808A


@dataclass(frozen=True)
class View:
    yaw: float   # degrees to camera right
    pitch: float  # degrees down

    def project(self, x, y, z):
        """Orthographic view. The sockets are recessed behind the bridge."""
        a, b = radians(self.yaw), radians(self.pitch)
        depth = z*cos(a) - x*sin(a)
        return x*cos(a) + z*sin(a), y*cos(b) + (depth-84)*sin(b)

    def socket(self, side):
        x, y = self.project(50*side, 0, 87-8*ease((abs(self.yaw)-30)/40))
        # Each lid follows its own tangent. The far lid vanishes behind the nose.
        lateral = cos(radians(self.yaw + 28*side))
        return x, y, max(0, lateral/.883)


def mane(c, t, yaw, lag, wound):
    """The roots turn with the skull. Longer locks follow the shoulders later."""
    turn = sin(radians(yaw))
    trail = sin(radians(lag))
    with place(c, -30*turn, 0):
        silk = wash(0, -87, 0, 323, INK, 0x28242D, 0x635C66, 0xABA4AB)
        for side in (-1, 1):
            with place(c, flip=side < 0):
                narrow = max(0, side*turn)
                c.scale(1-.83*narrow-.1*turn*side, 1)
                mark(c, "-8 -172 C142 -194 147 -54 147 17 Q137 98 182 158 "
                     "Q221 221 166 316 L-8 342Z", silk)
                wind = 22*sin(3.6*t+side)-54*side*trail
                # Pull the lower curls into a long S behind the raised arm.
                drift = wind+22*sin(3*t+side)
                end = 310+27*sin(t*3+2*side)
                for i, (knots, width) in enumerate((
                        ((71,20,153,125,289+wind,58,211+wind,239),113),
                        ((112,-4,72,115,202+wind,169,262+wind,76),61),
                        ((98,24,104,234,288+drift,101,225+drift,end+48),98),
                        ((95,36,205,132,121+wind,297,253+wind,end-65),77),
                        ((105,57,149,203,290+drift,146,261+drift,302),42),
                        ((116,13,108,112,228+wind,189,259+wind,65),19))):
                    x, y, u, v, a, b, r, h = knots
                    if wound:
                        h += 33
                    if i==3 and side<0:
                        r += 69
                        h -= 43
                    for d, w, color, alpha in (
                            (0, 1.24, INK, 247), (-13, .49, SILVER, 82),
                            (8, .38, INK, 219), (18, .07, SILVER, 134), (-15, .08, K, 229)):
                        hair(c, (x, y+d, u+d, v, a+1.6*d, b+d,
                                 r+d*.5, h+d*.7), color, width*w, 2, alpha)
                hair(c, (102,-43,120,113,203+wind,11,191+wind,137), K, 43, 1)
                hair(c, (130,-34,110,96,231+wind,52,203+wind,134), SILVER, 7, 2, 129)
                hair(c, (135,43,201,149,165+drift,293,221+drift,end+85), K, 12, 2)


def _lid(c, blink, gaze, look, surprise, width):
    """The iris moves inside the curved eye opening and stays round in profile."""
    upper = -18-6*surprise+(26+6*surprise)*blink
    lower = 18+5*surprise-10*blink
    corner = -13+6*blink
    inner = 8
    top = f"-32 {inner} C-19 {upper} 14 {upper} 34 {corner}"
    opening = top + f" C26 {lower} -4 {lower} -32 {inner}Z"
    if blink < .999:
        mark(c, opening, W)
        c.save()
        c.clipPath(path(opening), doAntiAlias=True)
        x, y = gaze*11, look*6-2
        r = 14.3-1.3*surprise
        with place(c, x, y):
            c.scale(min(1.35, 1/max(.1, width)), 1)
            oval(c, 0, 0, r, r, wash(0, -r, 0, r, K, 0x3A333D, 0x93808A))
            oval(c, 0, -1, r*.57, r*.73, INK)
            oval(c, 4, -4, 3.4, 3.4, W)
            oval(c, -5, 6, 1.8, 1.8, W, 190)
        c.restore()
        hair(c, (-29, 9, -3, lower, 24, lower, 35, corner), K, 2.2, 1, 200*(1-blink))
    hair(c, (-31, 7, -20, upper-10, 22, upper+3, 49, corner-14), RED, 13, 2)
    hair(c, (-34, 10, -21, upper-3, 14, upper, 46, corner-8), INK, 8, 2)
    hair(c, (11, upper+3, 27, upper+3, 32, corner, 48, corner-17), K, 4, 2)
    ridge = -25-11*surprise
    hair(c, (-34, ridge, -15, ridge-16, 16, -49, 46, -47+5*surprise), K, 8, 2)
    hair(c, (-32, ridge+1, -21, ridge-10, 5, ridge-14, 32, -47), K, 3, 1)


def _ear(c, t, side, turn, depth, skin, lag):
    # At zero yaw the ear root is outside the jaw in either drawing order.
    root = 105*depth+9*abs(turn)+15*(1-ease(abs(turn)*3))
    with place(c, side*root, -5+9*side*turn, flip=side < 0):
        c.scale(1-.57*max(0, side*turn)-.18*(1-ease(abs(turn)*3)), 1)
        mark(c, "-19 14 Q12 -7 66 -42 Q38 32 -13 47Z", skin)
        hair(c, (-17, 11, 5, -4, 24, -16, 69, -44), K, 5, 2)
        hair(c, (66, -43, 48, 5, 19, 40, -12, 46), K, 3, 2)
        hair(c, (0, 27, 4, 11, 34, -6, 37, -9), K, 4, 1)
        hair(c, (4, 29, 16, 18, 26, 18, 30, 6), K, 2.6, 1)
        visible = 1-ease((side*turn-.29)/.37)
        if not visible:
            return
        with place(c, 1, 36, visible, 4*sin(5*t+side) + side*lag):
            hair(c, (0, 0, 5, 16, -5, 39, 0, 56), K, 2.3, 1)
            oval(c, 0, 55, 11, 12, 0xAC2730)
            oval(c, -1, 52, 8, 8, RED, 179)


def _crown(c, t, turn, part, lag):
    """The part travels with the forehead. Only fine flyaways cross the face."""
    for side in (-1, 1):
        with place(c, part, -136, flip=side < 0):
            fold = side*turn
            c.scale(1-.53*fold, 1)
            mark(c, "-3 -3 C49 22 57 77 103 101 Q179 43 133 -8 "
                 "C119 -63 29 -91 -3 -43Z", INK)
            for j, (x, y, a, b, d, e, w) in enumerate((
                    (89, -132, 118, 64, 172, -36, 66),
                    (122, -72, 140, 96, 199, -4, 96),
                    (69, 64, 223, 23, 192, 137, 70),
                    (87, 92, 188, 12, 213, 106, 31))):
                u = d + side*lag*.39 + 8*sin(t*3.3+side+j)
                v = e + 12*sin(t*3.6+j*2+side)
                for off, scale, ink, alpha in ((0, 1, INK, 255), (-12, .32, SILVER, 74),
                                               (-5, .24, INK, 223), (17, .08, SILVER, 82)):
                    hair(c, (3, -22, x, y+off, a, b+off, u+off*.3, v+off*.37),
                         ink, w*scale, 2, alpha)
            hair(c, (66, -27, 100, 4, 158, 26, 197, -23), INK, 34, 2)
            hair(c, (123, 37, 189, 81, 217, 6, 226, 78), INK, 46, 2)
            hair(c, (123, 37, 191, 73, 200, 21, 221, 71), SILVER, 7, 2, 141)
            hair(c, (71, -20, 129, 35, 166, 10, 181, 4), SILVER, 4, 1, 164)
            hair(c, (131, 69, 172, 82, 132, 119, 219, 132), INK, 35, 2)
            hair(c, (116, 41, 177, 63, 97, 122, 217, 133), SILVER, 7, 2, 121)
            hair(c, (93, 36, 180, 83, 221, 97, 183, 172), INK, 18, 2)
            hair(c, (3, -9, 24, 16, 79, 79, 113, 83), INK, 13, 2)
            hair(c, (3, 0, 31, 30, 52, 107, 94, 154), INK, 3.6, 2)
            hair(c, (3, -6, 76, 31, 85, 89, 154, 78), INK, 25, 2)
            hair(c, (0, -6, 51, 16, 102, 105, 135, 78), SILVER, 4, 2, 139)
            hair(c, (85, 59, 178, 102, 190, 193, 151, 211), INK, 13, 2, 158)
            hair(c, (96, 72, 176, 118, 212, 187, 146, 226), SILVER, 5, 2, 133)
            if fold < 0:
                # Sweep a thin temple lock across the near cheek.
                strand = ease(-fold*1.7)
                hair(c,(4,1,47,94,108,69,74,205),INK,4.5*strand,1)
                hair(c,(83,70,68,142,105,165,134,184),INK,3.3*strand,2)
                hair(c,(12,0,29,68,76,104,157,62),INK,33*strand,2)
            if fold > 0:
                fall = ease(fold)
                hair(c, (31, 7, 139, 96, 113, 176, 174+16*sin(4*t), 238),
                     INK, 12*fall, 2)
                hair(c, (29, 6, 153, 114, 109, 171, 157+16*sin(4*t), 221),
                     K, 4*fall, 2)
            hair(c, (8, -33, 38, -68, 107, -57, 136, -8), SILVER, 8, 2, 104)
    hair(c, (part, -149, part-53, -202, part-84, -134, part-125, -110), INK, 19, 2)
    hair(c, (part, -157, part-41, -196, part-87, -152, part-137, -123), SILVER, 6, 2, 116)
    hair(c, (part, -154, part-2, -238, part-40, -270, part-106, -209+6*sin(t*3)), INK, 10, 2)
    hair(c, (part, -161, part+3, -243, part+77, -250, part+97, -215), K, 5, 1)


def portrait(c, t, view, lag, blink, gaze, look, smile, mouth, wound, surprise):
    turn = sin(radians(view.yaw))
    depth = cos(radians(view.yaw))
    swing = (view.yaw-lag)*.63
    skin = wash(-32*turn, -98, 15*turn, 108, W, 0xF0DDDA, 0xF9EDEC, W)
    # Keep the scalp above the bridge. In profile the cheek must open onto paper.
    with place(c, -36*turn, -62):
        oval(c, 0, -31, 146-12*abs(turn), 109, INK)
        oval(c, -15*turn, 6, 116-20*abs(turn), 102, INK)
    for side in (-1, 1):
        if side*turn >= 0:
            _ear(c, t, side, turn, depth, skin, swing)
    part, _ = view.project(0, -132, 73)
    chin, bottom = view.project(0, 121-10*abs(turn), 65)
    nose, tip = view.project(0, 41, 115)
    lip, line = view.project(0, 73, 90)
    bridge, seam = view.project(0, 0, 102)
    profile = ease((abs(turn)-.6)/.38)
    # The cheek sweeps towards the visible ear as the far eyelid disappears.
    with place(c, flip=turn < 0):
        x = abs(chin)
        a = -100+63*profile
        b = 100+5*profile
        point = 94+profile*max(0, abs(nose)-94)
        # As the chin crosses the face the far jaw shortens. Its control point
        # must stay inside the cheek, or the lips cut a notch into the outline.
        edge = 70+22*abs(turn)
        jaw = min(edge-1, 51+.68*x)
        cheek = (f"Q{b-1} 26 {point} {tip} "
                 f"Q{point-2+4*profile} {tip+4} {90+7*abs(turn)} {tip+8} "
                 f"Q{82+12*abs(turn)} {tip+19} {edge} {line} "
                 f"Q{jaw} 92 {x+13} {bottom-5}")
        near = (f"Q{x-51} 92 {a+30} {line} Q{a+18} {tip+19} {a+10} {tip+8} "
                f"Q{a+8} {tip+4} {a+6} {tip} Q{a+1} 26 {a} 0")
        outline = (f"{abs(part)} -138 Q{120-16*profile} -97 {b} 0 {cheek} "
                   f"Q{x} {bottom+5} {x-13} {bottom-5} {near} "
                   f"Q{a-20} -97 {abs(part)} -138Z")
        mark(c, outline, skin)
        with place(c):
            c.clipPath(path(outline), doAntiAlias=True)
            hair(c,(a, -12, a+16, 57, a+37, 80, x-8, bottom-2),
                 0xB09199, 48, 2, 64*abs(turn))
            hair(c,(a, -14, a+45, -41, abs(part)-62, -86, abs(part), -132),
                 0x97858D, 66, 1, 58*abs(turn))
        mark(c, f"{x-13} {bottom-5} {near}", K, 1.55, 165)
        hair(c, (x-15, bottom-6, x-6, bottom+3, x+6, bottom+3, x+15, bottom-6), K, 3.8, 2)
        mark(c, f"{b} 0 {cheek}", K, 1.55+profile, 165+80*profile)
        c.clipPath(path(outline), doAntiAlias=True)
        with place(c, flip=turn < 0):
            for side in (-1, 1):
                x, y, width = view.socket(side)
                if width < .025:
                    continue
                with place(c, x, y, flip=side < 0):
                    c.scale(width, 1)
                    _lid(c, blink, side*gaze, look, surprise, width)
                    if wound:
                        mark(c, "-13 34 L21 42 M4 31 L24 37 M-9 44 L4 48", K, 2, 148)
            mx, my = view.project(0, -25, 97)
            with place(c, mx, my):
                c.scale(depth, 1)
                mark(c, "0 3 C-4 -19 -19 -50 0 -73 C17 -47 6 -32 0 3",
                     wash(0, -66, 0, 2, 0xDF756D, RED, 0xE0554F))
            hair(c, (bridge, seam+4, bridge-1, seam-3, bridge, seam-12,
                     bridge+2*turn, seam-17), K, 2.7, 1)
            with place(c, nose-5*turn, tip, flip=turn > 0):
                hair(c, (-5, -3, -4, 2, -3, 5, 4, 6), K, 5, 1, 255*(1-profile))
            with place(c, lip, line):
                c.scale(.4+.6*depth, 1)
                oval(c, 0, 0, 13, 7*mouth, 0x594045, mouth*230)
                oval(c, 0, 1, 7, 4*mouth, W, 234*mouth)
                hair(c, (-17, -6*smile, -5, 4*smile-6*mouth, 6, 4*smile-6*mouth,
                         17, -6*smile), INK, 3.6, 1)
    for side in (-1, 1):
        if side*turn < 0:
            _ear(c, t, side, turn, depth, skin, swing)
    _crown(c, t, turn, part, swing)
