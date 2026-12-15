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
    # The skull takes the hit first. The haunch stays high until the arc
    # rolls through the shoulder, then overtakes it at the bottom of the fall.
    spin=key(n,(1153,7),(1170,3),(1188,-9),(1193,-21),(1197,-34),
             (1200,-75),(1206,-147),(1212,-237),(1217,-302))
    drive=ease((n-1161)/30)
    drop=ease((n-1190)/9)
    sx=153+21*drive
    sy=71-15*drop
    hip=(-303-47*drive,67-80*drive-72*drop)
    if n>1156:
        # A widening arc of ink slips from the haunch as the body tumbles.
        u=ease((n-1156)/22)
        bend=ease((n-1190)/5)
        fade=ease((n-1156)/4)*(1-ease((n-1201)/14))
        turn=ease((n-1194)/7)
        theta=radians(spin)
        root=x+size*((sx-hip[0])*cos(theta)-(sy+hip[1])*sin(theta))
        base=y+size*((sx-hip[0])*sin(theta)+(sy+hip[1])*cos(theta))
        for j in range(22):
            q=37*sin(j*4.5)
            h=5*j-53
            hair(c,(root+q,base+h,root+171-205*turn+q,base+141-509*bend+h,
                    952+q+129*bend,351-743*bend+h,1099+q+136*bend,258+499*u-167*bend),
                 K,109-4*j if j<10 else 4+j%4,2,(105 if not j else 43)*fade)
    reach=sin(4*n/30)
    heel=ease((n-1174)/19)
    fore=(76-51*drive-92*drop,39+12*reach+158*drop)
    far=(64-104*drive-87*drop,337+17*reach-81*drop)
    hind=(-104-139*drive,241-102*heel-154*drop)
    other=(-154-77*drive,361-137*heel-241*drop)
    with place(c,x,y,size,spin,True):
        with place(c,-sx,sy,1.12):
            flank(c,n/30,hip,(fore,far,hind,other),drop*.48,1,(sx/1.12,-sy/1.12))
        wisp(c,-352,-56,n*.07,1.1)
    beast(c,x,y,size,t=n/30,side=-1,tilt=tilt,full=False,openjaw=.44+.12*reach)


def _rear_pose(n):
    # Shoulder then hip. Keep the grounded foot targets in field space, since
    # the rib cage, the heel and the head turn on different exposures.
    return _curve(n,(2349,725,114,358,94,1.48),(2356,714,126,382,104,1.35),
                  (2364,628,158,476,130,.97),(2368,671,192,493,191,.91),
                  (2372,735,168,537,239,.76),(2378,722,230,590,337,.619),
                  (2385,730,212,582,326,.616),(2390,711,216,574,327,.61),
                  (2395,661,303,570,286,.56),(2398,666,347,564,301,.545),
                  (2402,707,361,564,349,.548),(2404,764,310,595,340,.569),
                  (2405,1267,40,901,221,.78),(2407,1468,-112,1131,73,.7),
                  (2410,1732,-230,1345,-38,.61))


def _contacts(n):
    lift=ease((n-2370)/10)*(1-ease((n-2390)/7))
    launch=ease(n-2404)
    reach=ease((n-2363)/9)
    retreat=ease((n-2405)/5)
    front=(492+188*reach+169*lift+825*launch+457*retreat,478-132*lift-518*launch)
    far=(884-51*reach+8*lift+652*launch+548*retreat,469-211*lift-482*launch)
    hind=(419+157*launch+568*retreat,461-105*launch-226*retreat)
    back=(541+71*reach+126*launch+382*retreat,470-27*launch-381*retreat)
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
    x,y,scale,angle,side,jaw=_curve(n,
        (2349,1098,161,1.43,16,.08,0),(2355,1082,148,1.43,19,.04,0),
        (2361,750,263,.92,25,.04,0),(2365,747,301,.87,17,0,0),
        (2366,829,131,1.16,-2,1,.88),(2368,832,121,1.17,-3,1,.98),
        (2369,898,-9,1.59,-8,.47,1),(2370,903,-14,1.58,-8,.43,1),
        (2371,892,-46,1.02,-10,.26,1),(2372,881,-50,.98,-11,.19,1),
        (2373,796,-42,.72,-5,-.09,1),(2375,771,-29,.69,-1,-.33,1),
        (2376,739,48,.58,5,-.57,1),(2378,731,52,.56,8,-.62,1),
        (2379,733,68,.56,12,-.75,1),(2384,730,69,.55,14,-.76,.99),
        (2389,724,74,.56,13,-.73,.97),(2391,721,74,.56,13,-.7,.93),
        (2392,661,184,.55,10,-.21,.04),
        (2395,667,274,.56,15,-.10,.05),(2398,737,312,.54,21,.16,.03),
        (2400,788,315,.5,21,.31,.0),(2403,826,345,.47,21,.63,0),
        (2404,828,354,.47,21,.67,0),(2405,1440,5,.66,-26,1,0),
        (2408,1750,-180,.65,-20,1,0))
    with place(c,sx,sy,s):
        flank(c,n/30,hip,offsets,launch,0,((x-sx)/s,(y-sy)/s))
    lift=key(n,(2351,.61),(2366,1),(2381,0),(2396,.94),(2404,.37))
    beast(c,x,y,scale,t=n/30,side=side,tilt=angle,full=False,openjaw=jaw,
          lift=lift,upward=2366<=n<2392)
    if n<2366:
        wisp(c,x+332,y-87,n/30,1.04)
    if n<2406:
        for i in (-1,1):
            hair(c,(640+i*110,492,640+i*206,420,638+i*373,498,644+i*525,451),W,65,2,117)


def _bound(n,x,y,scale,pitch):
    """Unproject the two wrist contacts as the spine pivots over the ledge."""
    crash=1-ease((n-2423)/6)
    arrival=ease((n-2417)/4)
    stretch=ease(n-2461)
    compress=ease((n-2450)/5)*(1-ease((n-2457)/5))
    step=sin((n-2435)*.247)
    sx=211-126*crash-58*stretch
    sy=13-144*crash-24*step+47*compress
    a=radians(pitch)
    def plant(u,v,dx,dy,foot):
        reach=(x-u)/scale+sx
        height=(v-y)/scale-sy
        px=reach*cos(a)+height*sin(a)-dx
        py=height*cos(a)-reach*sin(a)-dy
        contact=arrival*crash
        return (px*contact+foot[0]*(1-contact),py*contact+foot[1]*(1-contact))
    near=plant(868,468,-51,16,(146+197*compress-74*step,292-109*compress-242*stretch))
    far=plant(988,494,63,29,(64+89*step,317-243*stretch))
    # The far hind paw folds against the spine on entry and emerges last.
    hind=((1-crash)*(-146+119*step-296*stretch)+156*crash,304-156*stretch-316*crash)
    other=((1-crash)*(-19-87*step-307*stretch)+128*crash,248-189*stretch-261*crash)
    return sx,sy,(-419-194*stretch+72*crash,-18-52*step),(near,far,hind,other)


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
    pitch=key(n,(2421,93),(2426,47),(2431,22),(2436,-6),(2447,3),(2454,23),(2461,28),(2462,-19))
    sx,sy,hip,feet=_bound(n,x,y,scale,pitch)
    with place(c,x,y,scale,flip=True):
        with place(c,-sx,sy,1,pitch):
            a=radians(pitch)
            neck=(sx*cos(a)-sy*sin(a),-sy*cos(a)-sx*sin(a))
            flank(c,n/30,hip,feet,ease(n-2461),0,neck)
    dive=1-ease((n-2421)/9)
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
