"""The healing shot's shoulder, elbow, cuff and articulated hand."""

from dataclasses import dataclass

from xcm.engine.brush import ease, place
from .strokes import K, W, hair, mark, mix, shape, wash


@dataclass(frozen=True)
class Reach:
    # Body coordinates. The wrist is the midpoint of the cuff's curved lip.
    wrist: tuple[float, float]
    elbow: tuple[float, float]
    roll: float
    grip: float
    shrug: float
    lift: bool = False
    palms: bool = False


def _fingers(c, grip, skin):
    # Back of the right hand. The thumb folds behind the metacarpals first.
    thumb = ease(grip*1.75)
    with place(c, -36, -36, 1, -32 + 56*thumb):
        shape(c, "-11 9 Q-16 -26 -9 -35 C-7 -69 9 -65 9 -46 L14 -9 L20 6Z",skin,2.8)
        hair(c, (-9,-38,-5,-34,-2,-36,4,-31),K,1.6)
    mark(c,"-41 9 Q-65 -25 -57 -53 Q-29 -83 51 -46 Q63 -25 41 13Z",skin)
    hair(c,(-56,-51,-66,-34,-49,6,-34,15),K,3.7,2)
    hair(c,(50,-51,60,-26,61,-10,41,14),K,4.4,2)
    # Little finger rolls first. A bent proximal joint presents a wider knuckle.
    for i in range(4):
        fold = ease((grip-.055*(3-i))/.835)
        x = -44+i*29
        y = -39+abs(i-1)*4
        length = (94,108,93,68)[i]*(1-fold)+(47,51,48,39)[i]*fold
        dx = (14,25,25,23)[i]*(1-fold)+(-3,0,1,3)[i]*fold
        w = 9+7.6*fold-1.1*(i==3)
        with place(c,x,y):
            tip = -length
            joint = -.55*length
            left = -w
            right = w
            mark(c,f"{left} 12 Q{left-1} {joint} {dx-w} {tip+7} "
                 f"C{dx-w*.8} {tip-11} {dx+w} {tip-7} {dx+w} {tip+6} "
                 f"Q{right+3} {joint} {right} 12Z",skin)
            mark(c, f"{dx-w} {tip+7} C{dx-w*.8} {tip-11} {dx+w} {tip-7} "
                 f"{dx+w} {tip+6}",K,2.7)
            hair(c,(dx-w,tip+5,left,joint,left,0,left+3,14),K,4.2,2)
            hair(c,(dx+w,tip+5,right+1,joint,right,0,right,12),K,
                 3.6 if i==3 else 2.8,2,255 if i==3 else 255*(1-fold))
            hair(c,(dx-w+3,joint,dx-7,joint+4,dx-1,joint+2,dx+2,joint+3),
                 K,1.2,1,140*(1-fold))
    hair(c,(-47,-23,-38,-14,-21,-17,-14,-14),K,1.7,1,85*(1-grip))


def _open(c, skin, inward):
    # The palm turns edge-on as the forearm crosses the breastplate.
    c.save()
    c.scale(1-.22*inward,1)
    shape(c,"10 -21 Q28 -31 51 -48 Q74 -59 58 -32 L12 14Z",skin,2.5)
    shape(c, "-37 16 L-47 -50 Q-52 -71 -53 -92 C-55 -116 -37 -107 -34 -81 "
          "L-28 -53 Q-32 -88 -30 -119 C-27 -155 -11 -129 -10 -108 "
          "L-5 -64 L0 -119 C5 -145 17 -130 17 -107 L18 -58 "
          "Q33 -117 43 -96 Q47 -86 37 -51 L31 -24 Q19 20 -37 16Z",skin,3)
    hair(c,(-36,-87,-29,-59,-33,-48,-24,-29),K,3)
    hair(c,(-10,-82,-6,-65,-13,-43,-9,-30),K,3.5)
    hair(c,(17,-90,19,-58,12,-50,11,-28),K,3)
    hair(c,(28,-28,12,-26,6,-22,2,-11),K,2,1)
    c.restore()


def _prayer(c, skin):
    shape(c, "0 8 L1 -135 Q4 -153 10 -137 L15 -92 Q20 -116 22 -91 "
          "L31 -26 Q34 -8 42 8Z",skin,2.5)
    mark(c,"5 -54 L10 -124 Q15 -140 16 -114 L16 -66 Q22 -83 22 -65 "
         "L22 -16 Q16 -35 16 -57 L13 -37Z",skin,1.9)
    hair(c,(16,-66,14,-36,14,-12,15,8),K,1.8)


def costume(c, reach, shade):
    skin = wash(0,88,0,320,mix(W,0xBEAFB1,shade),mix(0xFAEFEB,0xCEC5C5,shade))
    silk = wash(0,124,0,361,mix(W,0xC5BFBE,shade),mix(0xCFD5D7,0xA5A3A7,shade),0x868C91)
    # The two shoulders pull differently until the hands meet.
    shape(c,"-42 58 L-45 153 Q-56 173 -165 168 L-118 375 L128 375 "
          "L158 164 Q45 166 46 146 L39 59Z",silk,2)
    for side in (-1,1):
        with place(c,flip=side<0):
            tension = reach.shrug if side < 0 or reach.lift else 0
            y = 132-13*tension
            mark(c,"1 189 Q-2 155 44 131 L51 156 Q41 186 1 189",0x5C575D)
            if side < 0:
                hair(c, (8,206,29,200,37,193,50,173),K,3.2,1)
            # The inner sleeve and upper arm sit behind the folded epaulet.
            ex,ey = reach.elbow
            ex = abs(ex)
            if side>0 and not reach.lift:
                ex,ey=202,380
            shape(c,f"155 180 Q{ex} 198 {ex+34} {ey} "
                  f"Q{ex+9} {ey+52} {ex-35} {ey+9} L125 242Z",skin,3)
            mark(c,f"48 151 Q124 {200-25*tension} 210 {y} Q235 {y+35} 185 214 "
                 "L175 203 Q145 288 51 268Z",silk)
            hair(c,(53,154,123,204-32*tension,178,y+21,211,y),K,2.4,1)
            hair(c,(211,y,233,y+29,207,188,186,215),K,4,2)
            hair(c,(211,y,148,y+33,188,273,60,269),K,11,2)
            hair(c,(66,166,78,200,62,260-7*tension,34,283),K,2.2,1,175)
            hair(c,(82,167,71,225,59,248,48,309),0x686167,2.5,1,124)
            mark(c,f"148 {y+26} Q109 185 130 207 Q125 234 84 251 "
                 f"Q137 229 134 202 Q120 186 148 {y+26}",0x797279,a=187)
    mark(c,"-4 280 Q-36 252 -34 303 L3 339 L34 298 Q31 264 4 278Z",W,a=155)


def hands(c, reach, shade):
    skin = mix(0xFFFAF5,0xC3B9B9,shade)
    x,y = reach.wrist
    ex,ey = reach.elbow
    for side in ((-1,1) if reach.lift else (-1,)):
        with place(c,flip=side>0):
            # Keep forearm thickness across the two orientations of the elbow.
            if reach.palms:
                shape(c,"-292 299 Q-242 236 -178 252 Q-40 284 -24 242 "
                      "L-7 282 L-5 353 Q-136 355 -292 299Z",
                      wash(-165,237,-184,317,0x4E454E,K),3)
                hair(c,(-194,250,-232,262,-236,276,-247,285),W,3,2)
                with place(c,x,y+4,flip=True):
                    _prayer(c,skin)
                continue
            inward = ease((x+302)/185) if reach.lift else 0
            dx = 23-inward if reach.lift else 39
            bend = 16 if reach.lift else 49
            dy = 20*inward
            shape(c,f"{ex-40} {ey} Q{ex-37} {ey+49} {ex+42} {ey} "
                  f"Q{ex+44+9*inward} {y+83} {x+dx} {y+dy} L{x-dx} {y-dy} "
                  f"Q{x-bend} {y+72} {ex-40} {ey}Z",
                  wash(x-47,y,x+4,y+94,0x52494D,0x201C22,0x0D0B11),3)
            hair(c,(ex-28,ey,ex-22,ey-14,x-42,y+52,x-23,y+3),0x635D64,6,2,136)
            with place(c,x,y,1,reach.roll):
                if reach.lift:
                    with place(c,0,4,flip=inward>.5):
                        _open(c,skin,inward)
                    # A curved cuff projects beyond the heel of the palm.
                    # Keep the inner edge sharp where it joins the forearm.
                    lip=wash(-36,-15,5,55,0x8E8488,0x524953,0x18141A)
                    shape(c,"-56 -31 Q9 -17 27 7 L19 35 L-22 60 "
                          "Q-23 -5 -56 -31Z",lip,2.5)
                    mark(c,"-19 11 Q8 3 27 9 L10 68 L-21 58Z",lip)
                    hair(c,(-46,-25,-24,-9,-20,17,-17,57),0xB8ABAB,4,1,162)
                    continue
                _fingers(c,reach.grip,skin)
                mark(c,"-42 9 Q-26 -17 37 0 L39 20 Q-12 17 -38 25Z",
                     wash(-36,2,33,7,0x4E484F,0x161319))
                hair(c,(-42,10,-34,-10,0,-10,38,1),K,4.2,2)
