"""The weight-bearing contacts, independent head turns and airborne poses."""

from math import cos, radians, sin
from xcm.engine.brush import place, key, ease
from .nian import beast
from .lion import mane
from .prowl import flank, wisp
from .strokes import K, W, hair


def _curve(n,*knots):
    times,*columns=zip(*knots,strict=True)
    return tuple(key(n,*zip(times,column)) for column in columns)


def tumble(c,n):
    x,y,size,tilt=_curve(n,(1153,1220,218,2.91,-18),(1154,566,54,.75,-23),
                         (1170,509,69,.67,-18),(1189,435,107,.57,-34),
                         (1192,423,117,.56,-39),(1194,412,183,.44,-89),
                         (1197,412,197,.411,-102),(1199,455,324,.3,-147),
                         (1206,561,296,.13,-207),(1211,646,256,.083,-279),
                         (1217,689,113,.032,-328))
    spin=tilt+23
    if n>1156:
        # A widening arc of ink slips from the haunch as the body tumbles.
        u=ease((n-1156)/22)
        bend=ease((n-1190)/5)
        fade=ease((n-1156)/4)*(1-ease((n-1201)/14))
        turn=ease((n-1194)/7)
        theta=radians(spin)
        root=x+size*(567*cos(theta)-153*sin(theta))
        base=y+size*(567*sin(theta)+153*cos(theta))
        for j in range(22):
            q=37*sin(j*4.5)
            h=5*j-53
            hair(c,(root+q,base+h,root+171-205*turn+q,base+141-509*bend+h,
                    952+q+129*bend,351-743*bend+h,1099+q+136*bend,258+499*u-167*bend),
                 K,109-4*j if j<10 else 4+j%4,2,(105 if not j else 43)*fade)
    follow=ease((n-1163)/28)
    reach=sin(4*n/30)
    with place(c,x,y,size,spin,True):
        with place(c,-205,95,1.12):
            flank(c,n/30,(-344,72-97*follow),
                  ((109,69+18*reach),(64-94*follow,289+17*reach),
                   (-62-122*follow,246-68*follow),(-76-95*follow,382-89*follow)),fall=1)
        wisp(c,-352,-56,n*.07,1.1)
    beast(c,x,y,size,t=n/30,side=-1,tilt=tilt,full=False,openjaw=.44+.12*reach)


def _rear_pose(n):
    # Shoulder then hip. Keep the grounded foot targets in field space, since
    # the rib cage, the heel and the head turn on different exposures.
    return _curve(n,(2349,725,114,358,94,1.48),(2356,714,126,382,104,1.35),
                  (2364,628,158,476,130,.97),(2368,671,192,493,191,.91),
                  (2372,735,168,537,239,.76),(2378,738,216,590,337,.595),
                  (2390,711,206,574,327,.58),(2395,674,296,570,286,.56),
                  (2400,674,343,564,301,.525),(2404,709,359,564,337,.538),
                  (2405,1316,43,985,215,.78),(2407,1538,-145,1170,62,.7),
                  (2410,2105,-309,1523,-91,.55))


def _contacts(n):
    lift=ease((n-2370)/10)*(1-ease((n-2390)/7))
    launch=ease(n-2404)
    reach=ease((n-2363)/9)
    retreat=ease((n-2405)/5)
    front=(492+188*reach+166*lift+471*launch+878*retreat,478-139*lift-458*launch)
    far=(884-51*reach+8*lift+594*launch,469-211*lift-381*launch)
    hind=(419+218*launch+916*retreat,461-135*launch-360*retreat)
    back=(541+71*reach+84*launch+987*retreat,470-202*launch-322*retreat)
    return front,far,hind,back


def _stance(n):
    sx,sy,hx,hy,s=_rear_pose(n)
    anchors=((sx-51*s,sy+16*s),(sx+63*s,sy+29*s),(hx,hy),(hx+86*s,hy+32*s))
    offsets=[((x-u)/s,(y-v)/s) for (x,y),(u,v) in zip(_contacts(n),anchors)]
    return sx,sy,s,((hx-sx)/s,(hy-sy)/s),offsets


def rear(c,n):
    """Sweep from right profile over the shoulders to the left, then crouch."""
    sx,sy,s,hip,offsets=_stance(n)
    launch=ease(n-2404)
    with place(c,sx,sy,s):
        flank(c,n/30,hip,offsets,launch)
    x,y,scale,angle,side,jaw=_curve(n,
        (2349,1098,161,1.43,16,.08,0),(2355,1082,148,1.43,19,.04,0),
        (2361,750,263,.92,25,.04,0),(2365,747,301,.87,17,0,0),
        (2366,827,157,1.166,-2,1,.88),(2368,830,143,1.194,-5,1,1),
        (2370,914,44,1.43,-18,.41,1),(2372,857,-43,.994,-11,.17,1),
        (2374,768,-12,.71,-7,-.34,1),(2376,750,54,.58,8,-.77,1),
        (2379,749,105,.58,13,-1,1),(2388,746,98,.58,11,-1,.96),
        (2390,719,108,.58,18,-1,.87),(2392,671,198,.58,10,-.24,.23),
        (2395,667,274,.56,15,-.10,.05),(2398,737,312,.54,21,.16,.03),
        (2400,788,315,.5,21,.31,.0),(2403,826,345,.47,21,.63,0),
        (2404,828,354,.47,21,.67,0),(2405,1440,5,.66,-26,1,0),
        (2408,1750,-180,.65,-20,1,0))
    lift=key(n,(2351,.61),(2366,1),(2381,0),(2396,.94),(2404,.37))
    beast(c,x,y,scale,t=n/30,side=side,tilt=angle,full=False,openjaw=jaw,lift=lift)
    if n<2368:
        wisp(c,x+332,y-87,n/30,1.04)
    if n<2406:
        for i in (-1,1):
            hair(c,(640+i*110,492,640+i*206,420,638+i*373,498,644+i*525,451),W,65,2,117)


def pursuit(c,n):
    """Pitch the shoulders down on entry and shift the chase to the haunches."""
    x,y,scale,angle,side,jaw=_curve(n,
        (2417,1278,42,.47,-83,-.61,0),(2421,1061,373,.48,-31,-.44,.12),
        (2423,1055,374,.48,-29,-.48,.08),(2426,908,489,.53,-41,-.76,0),
        (2431,904,504,.61,-28,-1,0),(2432,776,435,.7,-22,-1,.14),
        (2433,598,294,.795,-24,-1,.88),(2439,570,288,.856,-22,-1,1),
        (2445,554,287,.889,-23,-1,1),(2451,593,284,.91,-18,-1,.82),
        (2453,735,311,.792,-19,-1,.07),(2456,744,311,.797,-20,-1,.04),
        (2458,830,373,.854,-21,-1,.01),(2461,821,402,.876,-18,-1,.04),
        (2462,-115,-71,1.066,20,-1,.02),(2465,-699,-304,1,21,-1,.02),
        (2469,-1669,-626,.82,19,-1,.02))
    pitch=key(n,(2421,94),(2426,41),(2431,16),(2436,1),(2454,13),(2461,18),(2462,-19))
    launch=ease(n-2461)
    spring=ease((n-2450)/4)*(1-ease((n-2456)/5))
    dive=1-ease((n-2421)/9)
    step=sin((n-2436)*.23)
    with place(c,x,y,scale,flip=True):
        with place(c,-206,43,1,pitch):
            flank(c,n/30,(-418-197*launch,27-62*step),
                  ((116+166*spring-86*step,264-105*spring-241*launch),
                   (81+97*step,288-217*launch),
                   (-112+72*step-291*launch,262-192*launch),
                   (-31-76*step-203*launch,251-221*launch)),launch)
    beast(c,x,y,scale,t=n/30,side=side,tilt=angle,full=False,openjaw=jaw,lift=.68+.26*dive)
    for j in (-1,1):
        h=31*sin(n*.33+j)
        for i in range(9):
            v=9*sin(i*3.71)
            hair(c,(x+(797+v)*j,h,x+294*j,122+v,x+609*j,325+h+v,x+106*j,504+v),
                 W,39 if not i else i*1.6,2,164 if not i else 54)


def emerge(c,n):
    """Expose the actual crown first, then part the smoke at the horns."""
    rise=ease((n-2520)/13)
    with place(c,643,986-231*rise,1.53+.64*rise,-6+5*rise):
        mane(c,n/30,.08,rise)


def stream(c,n):
    """Trailing ink on the reversal. Let waves run out through the free tips."""
    for i in range(9):
        h=-222+i*53
        wave=sin(i*1.4+n*.12)
        drop=key(n,(2332,-651),(2336,-346),(2339,-76),(2343,34))+136*wave
        for j,(w,color) in enumerate(((77,K),(45,0x595258),(27,K),(8,0xB69E73),
                                      (5,K),(3,K),(1.6,K),(1,K),(3,K))):
            q=11*sin(4*j+i)
            middle=h+64*wave+q+drop*.28
            # The middle of the flyaway stays broad. Taper only the far end.
            tip = -1084+117*sin(3*i+1)
            hair(c,(-127,h+q,-433,h-274*wave+q,-668,middle,tip,h+drop+q),
                 color,w,2,172 if j!=3 else 100)
            hair(c,(-154,h+q,-400,h-183*wave+q,-726,middle+77*wave,
                    tip-52,h+drop-64*wave),color,w*.41,1,149 if j!=3 else 91)
