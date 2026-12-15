"""Nian's shoulder, hip and four foot targets, independent of the head."""

from math import atan2, degrees, hypot, sin

from xcm.engine.brush import place
from .strokes import K, W, hair, mark, shape, wash, bloom, oval
from .lion import SLATE, BRASS

FOAM = 0x95DFE2


def _paw(c, light, turn):
    with place(c,0,0,1,turn):
        shape(c,"-49 -13 Q-49 -50 13 -47 Q36 -43 41 -21 Q86 -13 71 33 "
              "Q56 53 37 48 Q9 68 -6 54 Q-41 63 -49 39 Q-60 21 -49 -13Z",light,4)
        for j in range(-1,3):
            with place(c,26*j-4,28-3*j*j,.9,-j*11):
                mark(c,"-15 23 Q-16 -23 5 -13 Q-9 -8 -10 22Z")
                mark(c,"-12 10 Q-10 34 15 45 Q8 27 12 13 Q5 -4 -12 10Z")


def _leg(c,x,y,dx,dy,back=False,far=False,curl=0,fall=False):
    """Lay the knee and hock on opposite sides of a line to the wrist."""
    length=hypot(dx,dy)
    bend=55+max(0,302-length)*.26
    angle=degrees(atan2(-dx,dy))
    shade=0x292831 if far else 0x353A40
    fur=wash(-43,-67,68,length+47,shade,SLATE,0x9B9CA1 if far else 0x787A80)
    if fall and far:
        fur=wash(50,-55,24,length+12,SLATE,0xAAA9AC,0xF5F3F9,0x827F89)
    with place(c,x,y,1,angle):
        with place(c):
            c.scale(1,length/291)
            if back:
                shape(c,f"-95 -51 C-119 55 -82 118 {bend-78} 157 Q25 174 -36 198 "
                      "Q-65 211 -36 286 L42 292 Q8 242 33 213 "
                      f"C{bend+55} 163 {bend+102} 42 88 -36 Q4 -119 -95 -51",fur,5)
                hair(c,(-97,-40,-106,131,108,132,-43,213),K,11,2)
                hair(c,(-84,20,-83,124,91,121,-29,223),W,37,2,129)
                hair(c,(105,-8,164,97,57,164,119,160),K,8,2)
            else:
                shape(c,f"-60 -44 C-116 29 {-bend-47} 120 {-bend} 168 "
                      "Q-43 196 -47 285 L44 293 Q22 207 51 158 "
                      "Q111 52 58 -26 Q5 -80 -60 -44",fur,5)
                hair(c,(-78,-9,-132,112,-21,129,-51,271),K,13,2)
                hair(c,(86,74,59,178,21,164,47,285),K,8,2)
                hair(c,(-41,171,-14,188,-28,231,-39,284),W,41,2,32)
                hair(c,(-104,127,-89,114,-87,79,-88,62),K,6,2)
            if not far:
                with place(c, 14 if back else -24, -4, .82, -12, back):
                    mark(c,"-68 15 Q56 1 57 109 C58 189 -40 196 -44 137 "
                         "Q-45 71 7 101 C-54 82 -37 197 14 156 "
                         "Q89 92 -68 15",BRASS,a=159)
                    hair(c,(-45,-2,-23,22,59,-28,56,107),BRASS,7,1,157)
        with place(c,0,length):
            _paw(c,0xA9A8AC if fall and far else 0x51545A,curl-angle*.45)


def wisp(c,x,y,t,weight=1):
    """Follow the larger blue flame with two loose flicks."""
    bend=48*sin(t*8)
    with place(c,x,y,weight,28*sin(t*4)):
        hair(c,(0,0,-99,48,-107,194,-192+bend,76),FOAM,33,2,202)
        hair(c,(-155,107,-213,115,-178,-16,-249+bend,-43),FOAM,24,2,188)
        hair(c,(-55,58,-26,12,-17,17,33,-51),FOAM,11,2,159)
        bloom(c,-109,84,88,FOAM,72)


def _tail(c,x,y,t,stretch,fall):
    wave=sin(5*t)
    h=136*wave+248*fall-181*stretch
    reach=328+171*stretch-203*fall
    with place(c,x-49,y-21):
        hair(c,(0,0,-231,-175,-111,h+95,-reach,h),K,34,2)
        hair(c,(0,0,-230,-159,-111,h+84,-reach,h),0x77757B,22,2)
        hair(c,(-11,-6,-234,-182,-115,h+108,-reach,h-2),K,4,2)
        with place(c,-reach,h,.86,20-54*fall-23*wave):
            shape(c,"4 0 C-13 -82 -76 -27 -131 -84 Q-118 -34 -67 -21 "
                  "Q-119 -21 -162 -52 C-126 47 -32 17 4 0Z",0x9FC8D0,4)
            hair(c,(-15,0,-93,65,-116,-23,-210,-31),K,6,1)


def front(c,t,roar):
    """The front feet remain under the weight when the chin rises."""
    oval(c,0,37,291,181,0x373C40)
    for i in (-1,1):
        with place(c,flip=i<0):
            with place(c,255,-56+27*roar):
                c.scale(1.25,1)
                _leg(c,0,0,13+27*roar,395-27*roar)
                hair(c,(17,143,66,183,-61,266,1,298),BRASS,12,1,172)
                hair(c,(-16,244,-16,192,31,206,33,237),BRASS,9,1,176)


def flank(c,t,hip,paws,stretch=0,fall=0):
    """The distal feet pass behind the rib cage. The near ones are inked last."""
    hx,hy=hip
    near,far,hind,other=paws
    _tail(c,hx,hy,t,stretch,fall)
    _leg(c,hx+86,hy+32,*other,True,True,fall=fall)
    _leg(c,63,29,*far,far=True,fall=fall)
    coat=wash(-137,-95,-231,168,0x373C40,0x52595E,0x999B9F if fall else 0x736F73)
    shape(c,f"89 -134 C-87 -187 -182 {hy-101} {hx+65} {hy-92} "
          f"C{hx-69} {hy-146} {hx-141} {hy+47} {hx-33} {hy+98} "
          f"C{hx+138} {hy+61} -186 162 -39 149 Q135 189 138 -43Z",coat,6)
    hair(c,(-39,-126,-133,-130,hx+139,hy-79,hx-27,hy-89),K,13,2)
    hair(c,(hx+68,hy+68,hx+208,hy+52,-208,189,-75,139),W,61,1,88)
    hair(c,(-149,hy-91,-278,hy-93,hx+129,hy-64,hx+28,hy-144),K,10,2)
    hair(c,(-2,82,-159,61,-69,-41,-232,-69),BRASS,8,2,174)
    _leg(c,hx,hy,*hind,True,fall=fall)
    _leg(c,-51,16,*near,curl=33*fall,fall=fall)
    wisp(c,hx+106,hy-62,t,.7)
    wisp(c,-28,126,t+1,.91)
