"""Nian at arm's length. Project landmarks around the neck, then ink in depth order."""

from dataclasses import dataclass
from math import cos, hypot, radians, sin

from xcm.engine.canvas import Matrix, Path
from xcm.engine.brush import ease, place
from .strokes import K, RED, W, hair, mark, oval, wash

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
        x, y = self.project(49*side, 1, 87-9*ease((abs(self.yaw)-37)/46))
        # Each lid follows its own tangent. The far lid vanishes behind the nose.
        lateral = cos(radians(self.yaw + 28*side))
        return x, y, max(0, lateral/.883)*(1-ease((abs(self.yaw)-75)/27))

    def contour(self, side, height, radius, back, front):
        """Contact of the viewing ray with an elliptical horizontal section.

        Project the tangent point itself so its depth contributes to the nod.
        The outline slides over the jaw as the head rotates.
        """
        a = radians(self.yaw)
        half = (front-back)/2
        dx, dz = radius*cos(a), half*sin(a)
        k = side/hypot(dx, dz)
        return self.project(radius*dx*k, height, (front+back)/2 + half*dz*k)

    def jaw(self, side):
        return (self.contour(side, 39, 89, -47, 98),
                self.contour(side, 72, 69, -29, 94),
                self.contour(side, 94, 39, 17, 89),
                self.contour(side, 111, 12, 63, 83))

    def ear(self, side):
        return (self.project(side*87, 5, 5),
                self.project(side*151, -39, -52),
                self.project(side*92, 39, -7))


def _head(c, view, skin, weight):
    """Paint the head facing right. Return the mask for eyes and lips."""
    profile = ease((view.yaw-44)/35)
    relief = profile * (1-ease((view.yaw-89)/16))
    near, far = view.jaw(-1), view.jaw(1)
    part = view.project(0, -142, 78)
    chin = view.project(0, 116, 77)
    temple = view.contour(-1, 0, 98, -51, 101)
    bridge = view.contour(1, 0, 98, -51, 101)
    x, y = far[0]
    tip = x+14*relief, y
    jaw_x, jaw_y = far[1]
    # Below the cheekbone, uninterrupted sweeps meet in a short chin stroke.
    outer = Path().moveTo(*bridge)
    outer.cubicTo(bridge[0]-1, bridge[1]+16, x+4*relief, y-10, *tip)
    outer.cubicTo(tip[0]+relief, y+4, x-1, y+9, x-3, y+11)
    outer.quadTo(jaw_x+3-4*relief, jaw_y-7, jaw_x+relief, jaw_y-3)
    outer.quadTo(jaw_x+2*relief, jaw_y, jaw_x-2, jaw_y+3)
    outer.cubicTo(jaw_x-8, jaw_y+13, far[2][0]+4*profile, far[2][1]+6, *far[3])
    outer.quadTo(chin[0]+2, chin[1], *chin)
    under = Path().moveTo(*chin)
    under.quadTo(chin[0]-3, chin[1], *near[3])
    under.cubicTo(near[2][0]-6, near[2][1]+2*profile, near[1][0]-8, near[1][1]+12, *near[0])
    under.quadTo(temple[0]+1, temple[1]+18, *temple)
    outline = Path().addPath(outer, Matrix.Translate(0, 0))
    outline.value.connectPath(under.value)
    outline.cubicTo(temple[0]-10, -87, part[0]-87, -124, *part)
    outline.quadTo(bridge[0]+28, -100, *bridge).close()
    mark(c, outline, skin)
    mark(c, outer, K, weight*(2+profile), 223)
    mark(c, under, K, 2*weight, 158-83*profile)
    hair(c, (*near[3], chin[0]-2, chin[1]+1, chin[0]+2, chin[1]+1, *far[3]), K, 3*weight, 2)
    with place(c):
        c.clipPath(outline, doAntiAlias=True)
        hair(c, (*temple, *near[0], *near[1], *near[3]), 0xA27D82, 34, 2, 48*profile)
        hair(c, (*temple, temple[0]+26, -69, part[0]-44, -58, *part), 0x68555A, 89, 2, 45)
    return outline


def mane(c, t, yaw, lag, wound):
    """The roots turn with the skull. Longer locks follow the shoulders later."""
    turn = sin(radians(yaw))
    trail = sin(radians(lag))
    with place(c, -30*turn, 0):
        silk = wash(0, -87, 0, 323, INK, 0x28242D, 0x635C66, 0xABA4AB)
        for side in (-1, 1):
            with place(c, flip=side < 0):
                narrow = max(0, side*turn)
                c.scale(1-.76*narrow-.06*turn*side, 1)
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
                # The outer curl lifts clear of the main mass during the turn.
                for offset, w, col, opacity in ((0, 84, INK, 240), (9, 34, SILVER, 80),
                                                 (18, 15, K, 170), (-24, 8, K, 219)):
                    hair(c, (132, 8, 177, 204+offset, 299+wind, 123+offset,
                             309+wind, 67+offset), col, w, 2, opacity)
                hair(c, (110, 11, 225, 20, 295+wind, 98, 261+wind, 197), K, 18, 2)
                hair(c, (137, -70, 148, 62, 199, 13, 276+wind, 71), K, 40, 2)


def _lid(c, blink, gaze, look, surprise, width, profile, prayer):
    """Wrap the lids about a round iris. The near pupil turns into a narrow ellipse."""
    open_eye = 1-blink
    upper = 8-(26+5*surprise)*open_eye
    lower = 8+(11+5*surprise)*open_eye
    corner = -18+7*blink
    lash = (-31, 8, -17, upper-1, 17, upper+4*blink, 36, corner)
    if open_eye:
        opening = Path().moveTo(-31, 8).cubicTo(*lash[2:]).cubicTo(28, lower, -6, lower, -31, 8)
        mark(c, opening, W)
        with place(c):
            c.clipPath(opening, doAntiAlias=True)
            r = 13.3-1.4*surprise
            x, y = -3+gaze*10-3*profile, look*6.2-1
            with place(c, x, y):
                c.scale(min(1.35, 1/max(.1, width))*(1-.32*profile), 1)
                oval(c, 0, 0, r, r, wash(0, -r, 0, r, INK, 0x675B60, 0xBAB2B5))
                oval(c, 0, 0, r, r, K, 189, 1.7)
                oval(c, 0, -1, r*.49, r*.67, K)
                oval(c, 3, -4, 2.8, 2.8, W)
                oval(c, -5, 6, 1.3, 1.3, W, 190)
        hair(c, (35, corner, 29, lower, 0, lower, -21, 11), K, 3, 1, 216*open_eye)
    hair(c, (-30, 7, -20, upper-9, 22, upper+3, 43, corner-14), RED, 10, 2)
    hair(c, (43, corner-8, 22, upper+5*blink, -15, upper-4, -32, 11), INK, 8, 2)
    hair(c, (7, upper+3, 27, upper+3, 32, corner, 48, corner-17), K, 4, 2)
    ridge = -34-10*surprise+14*prayer
    hair(c, (-36, ridge, -22, ridge-12, 16, -44, 42, -48+6*surprise), K, 9, 2)
    hair(c, (-36, ridge+1, -28, ridge-10, 3, ridge-17, 33, -46), K, 3, 1)
    hair(c, (-32, 6, -30, -2, -24, -8, -15, -11), K, 1.8, 1, 210*blink)


def _ear(c, t, view, side, skin, swing):
    """The root is on the temple, the ear tip stands behind it in depth."""
    (a, b), (x, y), (u, v) = view.ear(side)
    fold = ease((side*view.yaw-16)/28)
    if fold >= 1:
        return
    with place(c, a, b, flip=side < 0):
        x, y, u, v = side*(x-a), y-b, side*(u-a), v-b
        # The front edge passes in front of the root at the back view.
        contour = Path().moveTo(-7, 1).quadTo(x*.32, y*.5, x, y)
        contour.cubicTo(x*.79, y*.23, x*.7, v-6, u-6, v+3)
        mark(c, contour, skin)
        hair(c, (-6, 4, 2, -9, .5*x, .68*y, x, y), K, 4.9, 1)
        mark(c, contour, K, 1.8)
        hair(c, (3, 22, 9, -1, x*.56, y*.49, x*.71, y*.63), K, 3.5, 1)
        hair(c, (4, 24, 17, 5, 22, 14, x*.4, y*.25), K, 2.1, 1)
        with place(c, u, v-2, 1, 4*sin(5*t+side) + side*swing):
            hair(c, (0, 0, 3, 15, -2, 35, 0, 44), K, 1.9, 1, 255*(1-fold))
            oval(c, 0, 44, 11.7, 11.8, 0xA7222C, 255*(1-fold))
            oval(c, -1, 41, 8, 8, RED, 183*(1-fold))


def _crown(c, t, view, lag, close, direction):
    """The part crosses the brow, then the near temple wipes across the eye."""
    turn = sin(radians(view.yaw))
    behind = ease((view.yaw-69)/39)
    profile = ease((view.yaw-35)/53)
    px, py = view.project(0, -137, 79)
    for side in (-1, 1):
        with place(c, px, py, flip=side < 0):
            fold = side*turn
            # Near locks wrap the skull. The distant tuft passes behind its arch.
            scale = 1-.37*fold-.32*max(0, fold)*profile
            c.scale(scale, 1-.33*max(0, fold)*profile)
            tip = 120+56*max(0,-fold)
            drop = 40*profile+48*behind if side<0 else -23*profile
            u = tip+.52*lag*side
            h = 106+drop
            mark(c, f"-3 -3 C47 31 {tip-50} {h+4} {tip} {h} "
                 f"Q{tip+56} -58 80 -66 Q33 -78 -3 -42Z", INK)
            for j, (x, y, a, b, d, e, w) in enumerate((
                    (49, -113, 122, 14, 164, -56, 83),
                    (108, -79, 118, 122, 202, -36, 105),
                    (66, 61, 176, 55, 214, 32, 76),
                    (73, 86, 153, 39, 209, 113, 44))):
                m = d + side*lag*.5 + 11*sin(t*3.3+side*direction+j)
                n = e + 13*sin(t*3.6+j*2+side*direction)
                if close:
                    m -= 54
                for off, r, ink, alpha in ((0, 1, INK, 255), (-12, .41, SILVER, 130 if j==0 else 43),
                                           (-8, .26, INK, 143), (18, .06, SILVER, 81)):
                    hair(c, (2, -16, x, y+off, a, b+off, m+off*.3, n+off*.37),
                         ink, w*r, 2, alpha)
            hair(c, (3, -5, 26, 9+drop, 60, 89+drop, u, 79+drop), INK, 40, 2)
            hair(c, (5, -7, 28, 7+drop, 69, 89+drop, u+25, 59+drop), SILVER, 7, 2, 122)
            if not close:
                hair(c, (77, 45, 184, 128, 174, -4, 238, 132), INK, 68, 2)
                hair(c, (92, 57, 176, 122, 196, 12, 235, 118), SILVER, 8, 2, 88)
                hair(c, (81, 41, 165, 139, 176, 119, 252, 67), INK, 74, 2)
                hair(c, (86, 49, 142, 143, 217, 114, 249, 75), SILVER, 8, 1, 93)
            hair(c, (8, -31, 42, -72, 115, -59, 145, -23), SILVER, 9, 2, 125)
    hair(c, (px, py-4, px-53, py-66, px-109, py-23, px-166, py-10), INK, 24, 2, 255*turn)
    hair(c, (px, py-15, px-41, py-63, px-87, py-16, px-137, py+10), SILVER, 6, 2, 116*turn)
    with place(c, px, py, flip=direction<0):
        hair(c, (0, -16, -2, -104, -40, -135, -106, -70+6*sin(t*3)), INK, 9, 2)
        hair(c, (0, -12, 3, -87, 77, -121, 97, -72), K, 4, 1)
    if profile:
        ear, _, lobe = view.ear(-1)
        hair(c, (ear[0]-53, -114, ear[0]-89, -1, lobe[0]-27, 27,
                 lobe[0]-16, lobe[1]+7), INK, 160*profile, 2)
        hair(c, (ear[0]-47, -139, ear[0]-127, -27, lobe[0]-47, 43,
                 lobe[0]-26, lobe[1]+65), INK, 98*profile, 2)
        hair(c, (ear[0]-47, -136, ear[0]-138, -11, lobe[0]-46, 71,
                 lobe[0]-11, lobe[1]+84), SILVER, 17*profile, 2, 65)
        hair(c, (px-4, py+6, px-36, py+123, ear[0]-34, py+85, ear[0]-66, py+34),
             SILVER, 16*profile, 2, 137)


def _tresses(c, view, t, lag, prayer):
    px, py = view.project(0, -137, 79)
    profile = ease((view.yaw-24)/46)
    behind = ease((view.yaw-84)/21)
    for side in (-1,1):
        temple = view.project(side*105, -33, 27)
        u, v = view.project(side*103, 57, 4)
        if side>0:
            u += 104*profile
        sway = side*13*sin(t*3.2)+lag*.61
        # Let the fine ends lag the jaw and cross the near earring.
        hair(c, (px, py, px+side*42, -67, temple[0]+38*side, -14, u+sway, v+17),
             INK, 3.3, 2)
        hair(c, (px+3*side, py-4, px+side*32, -68, *temple, u+19*side, v),
             SILVER, 4.8, 1, 131)
    if behind:
        hair(c, (px, py, px+12, -16, 112, 55, 78+sway, 90), K, 3.3, 2, 140*behind)
    if prayer:
        hair(c, (px, py, px+6, -42, -201+135*profile, -17, -116+94*profile, 111),
             K, 3.5, 2, 184*ease(view.yaw/17))


def portrait(c, t, view, lag, blink, gaze, look, smile, mouth, wound, surprise, *, prayer=False):
    direction = -1 if view.yaw < 0 else 1
    with place(c, flip=direction < 0):
        _turned(c, t, View(abs(view.yaw), view.pitch), direction*lag, blink,
                direction*gaze, look, smile, mouth, wound, surprise, prayer, direction)


def _turned(c, t, view, lag, blink, gaze, look, smile, mouth, wound, surprise, prayer, direction):
    angle = radians(view.yaw)
    turn, depth = sin(angle), cos(angle)
    swing = .63*(view.yaw-lag)
    profile = ease((view.yaw-38)/40)
    hidden = ease((view.yaw-86)/15)
    face_light = wash(-32*turn, -98, 15*turn, 108, W, 0xF0DDDA, 0xFAEFEC, W)
    with place(c, -39*turn, -67):
        oval(c, 0, -26, 142-16*turn, 112, INK)
        oval(c, -17*turn, 3, 108-16*turn, 102, INK)
    clip = _head(c, view, face_light, 1 if prayer else 1.33)
    with place(c):
        c.clipPath(clip, doAntiAlias=True)
        for side in (-1, 1):
            x, y, width = view.socket(side)
            if width < .025:
                continue
            with place(c, x, y, flip=side < 0):
                c.scale(width, 1)
                _lid(c, blink, side*gaze, look, surprise, width, profile, prayer)
        if wound:
            for side in (-1, 1):
                if side>0 and view.yaw>36:
                    continue
                x, y = view.project(66*side, 32, 61)
                with place(c, x, y, flip=side < 0):
                    mark(c, "-15 1 L15 9 M5 -1 L21 4", K, 2, 169*(1-ease((side*view.yaw-8)/28)))
            x, y = view.project(-31, 84, 68)
            mark(c, f"{x} {y} L{x-11} {y+5} M{x+10} {y+3} L{x+7} {y+7}", K, 2, 163)
        if depth > 0:
            mx, my = view.project(0, -20, 97)
            with place(c, mx, my):
                c.scale(depth, 1)
                mark(c, "0 3 C-4 -19 -19 -50 0 -73 C17 -47 6 -32 0 3",
                     wash(0, -66, 0, 2, 0xDF756D, RED, 0xE0554F))
        bridge, seam = view.project(0, 0, 100)
        hair(c, (bridge, seam+5, bridge-1, seam-3, bridge, seam-12,
                 bridge+3*turn, seam-19), K, 2.7, 1, 255*(1-hidden))
        x, y = view.project(0, 41, 111)
        with place(c, x-4*turn, y, flip=True):
            hair(c, (-5, -3, -4, 2, -3, 5, 4, 6), K, 5, 1, 255*(1-profile))
        if hidden < 1:
            x, y = view.project(0, 73, 91)
            with place(c, x-4*profile, y):
                c.scale(.4+.6*depth, 1-hidden)
                if mouth:
                    oval(c, 0, 0, 14, 8*mouth, 0x594045)
                    oval(c, 0, 1, 8, 5*mouth, W)
                hair(c, (-18, -6*smile, -5, 4*smile-8*mouth, 6, 4*smile-8*mouth,
                         18, -6*smile), INK, 3.9, 1)
    _crown(c, t, view, swing, prayer, direction)
    # A receding ear disappears behind the cheek, including the dangling bead.
    # At the frontal crossing both ears meet the same silhouette.
    for side in (-1,1):
        with place(c):
            distance = 160*ease(-side*view.yaw/48)
            if distance < 160:
                outside = Path().addPoly([(-230,-140),(230,-140),(230,200),(-230,200)], True)
                outside.value = outside.value.subtracted(clip.value.translated(distance, 0))
                c.clipPath(outside, doAntiAlias=True)
            _ear(c, t, view, side, face_light, swing)
    _tresses(c, view, t, swing, prayer)
