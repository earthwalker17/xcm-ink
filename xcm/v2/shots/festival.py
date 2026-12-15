"""Two braided ropes of firecrackers pull the camera into a winter sky."""
from math import sin, cos, pi, atan2, degrees
from random import Random

from xcm.engine import canvas as sk

from xcm.engine.brush import (INK, MILK, key, place, glow, draw as brush, line, dot, box,
                              wash, bloom, twig, paint)

RED = 0xE82416
GOLD = 0xFFC061


def _cracker(c, i, s):
    # Rolled paper, a ragged ink edge and a gold braid.
    ink = wash((0,-16),(0,16),0xA22A22,0xEF4732,0xF8361F,0xC7221C)
    brush(c,"-6 -15/41 -19 82 -13/85 19/33 12 -9 14",ink)
    brush(c,"-6 -13/11 -13 47 -20 82 -13/19 -12 -5 -10",0xFF6342)
    brush(c,"-8 11/53 9 85 19/50 12 -9 15",INK)
    dot(c,83,2,5.6,16.7,0x31191B)
    brush(c,"83 -11/93 0 83 16/86 0 83 -11",INK)
    if s>.6:
        rng=Random(i)
        for j in range(19):
            v=rng.uniform(-17,17)
            line(c,rng.uniform(-8,38),v,rng.uniform(39,89),v+.7,.48,
                 (0xFFCEA5 if j%3 else 0x711614),rng.randint(37,96))
        for k in range(6):
            dot(c,80+.7*k,13-k*4,.6,1.3,INK,120)


def _coil(c,n):
    zoom=key(n,(2747,.75),(2764,.95),(2785,2.08),(2802,2.6),(2818,2.45),(2836,1.04),(2857,1.24))
    cx=key(n,(2747,596),(2764,644),(2781,495),(2798,815),(2818,620),(2830,645))
    cy=key(n,(2747,230),(2763,250),(2780,-192),(2794,-115),(2805,108),(2818,197),(2830,257))
    phase=(n-2747)*.102
    for k in range(42):
        angle=k*.15+phase*.29
        r=650+71*sin(4*angle)
        def turn(f):
            a=angle+.47*f
            d=r+39*cos(4*a)-102*f
            return cx+d*cos(a),cy+d*.61*sin(a)
        twig(c,[turn(0),turn(.56),turn(1)],16+(k%4)*8,0x635968,k,12,2)
    def rosette(u, arm):
        a=phase+arm*pi+u*5.95
        r=(102+646*u)*zoom
        return cx+r*cos(a),cy+.60*r*sin(a)+85*sin(u*pi)
    for arm in range(2):
        if n<2756:
            u=max(0,(n-2747)/9)
            with place(c,634,544,.78+u*.37,176+arm*8-9):
                twig(c,[(arm*40,0),(arm*70-18,140),(arm*36+12,263),(arm*20,45+u*508)],
                     68,RED,arm+83)
                twig(c,[(21,0),(16,252),(50,462*u)],17,GOLD,arm+931)
            continue
        # A diminishing ribbon seen between the two cascades.
        pts=[rosette(j/55,arm) for j in range(56)]
        c.drawPath(sk.Path().addPoly(pts,False),paint(0xEB2613,157,zoom*9))
        for j in range(48):
            u=(j+.25+.16*sin(n*.17))/48
            if n<2763 and u>(n-2755)/8:
                continue
            x,y=rosette(u,arm)
            size=(.34+3.48*u**1.7)*zoom
            if -size*88<x<1280+size*88 and -size*88<y<540+size*88:
                ex,ey=rosette(u+.015,arm)
                angle=degrees(atan2(ey-y,ex-x))+(-1)**j*(18+29*u)+sin(83*u)*9
                if n<2773:
                    with place(c,x,y,size*.74,angle):
                        brush(c,"0 0/28 -15 64 -22 78 0/60 11 32 16 0 0",RED)
                else:
                    with place(c,x,y,size,angle):
                        _cracker(c,j,size)
        for j in range(8):
            d=sin(j*4.91)*(j+2)*2.5
            gold=[(x+cos(i*.14+phase)*d,y+sin(i*.14+phase)*d) for i,(x,y) in enumerate(pts)]
            c.drawPath(sk.Path().addPoly(gold,False),paint(GOLD,115,zoom*(1.4+j%3)))
    # The small beast runs behind the near coil and emerges as it opens.
    if 2798<=n<=2862:
        from xcm.v2.characters.cub import alarm
        alarm(c,n)
    # The camera dives below one strand and skims its paper cylinders.
    if 2772<=n<2830:
        deck=key(n,(2772,809),(2784,329),(2794,256),(2807,445),(2819,389),(2830,899))
        for layer in range(3):
            for j in range(-3,12):
                x=181*j-((n-2772)*39)%181
                j+=(n-2772)*39//181
                h=deck+layer*121+78*sin(x*.003+phase)+26*sin(j*17+layer)
                with place(c,x,h,4+layer*.89,(-1)**layer*(26+18*sin(phase+j))):
                    _cracker(c,j,3)
        for j in range(37):
            d=sin(15.8*j)*29
            p=sk.Path().moveTo(-100,deck-108+d).cubicTo(490,deck-88+d,843,deck+175+d,1400,deck-27+d)
            c.drawPath(p,paint(GOLD,87,3))


def _flash(c,x,y,r,seed):
    rng=Random(seed)
    glow(c,x,y,r,0xFFE68B,246)
    glow(c,x,y,r*.87,0xFF9C3C,208)
    with place(c,x,y,r*.01,seed):
        for i in range(24):
            with place(c,0,0,rng.uniform(.48,1.4),i*15+rng.uniform(-5,5)):
                brush(c,"0 0/-2 -63 2 -78 5 -95/14 -45 7 -18 0 0",
                     wash((0,0),(0,-94),MILK,0xFFEC8E,0xFF783C),a=rng.randint(144,252))
        glow(c,0,0,57,MILK,255)
        dot(c,0,0,19,19,MILK)


def _burst(c,n,start,x,y,r,hue,seed,span=38):
    u=(n-start)/span
    if not 0<=u<1:
        return
    rng=Random(seed)
    reach=r*(1-(1-u)**(2.1 if seed==39 else 3))
    a=min(1,(1-u)*1.85)
    glow(c,x,y,max(1,r*(.35+.4*u)),hue,98*(1-u)**4)
    count = 48 if seed==39 else 36
    for j in range(count):
        angle=2*pi*(j+rng.uniform(-.33,.33))/count
        v=rng.uniform(.66,1.02)
        dx,dy=cos(angle)*reach*v,sin(angle)*reach*v
        g=r*(1.29 if seed==39 else .74)*u*u
        w=(1.14+r*.021)*rng.uniform(.46,1.33)
        tail=1-rng.uniform(.39,.94)*(1-.63*u)
        intensity=rng.uniform(.53,1)*a*(1 if seed==39 else .68)
        for k in range(5):
            t=tail+(1-tail)*k/5
            q=t+(1-tail)*.2
            xy=(x+dx*t,y+dy*t+g*t*t,x+dx*q,y+dy*q+g*q*q)
            alpha=255*intensity*(k+3)/7
            line(c,*xy,w*2.3,hue,alpha*.24)
            line(c,*xy,w,hue,alpha)
        dot(c,x+dx,y+dy+g,w*.53,w*.51,0xFFF3C1 if seed!=39 else 0xFFAC92,255*intensity)


def _night(c,n):
    descent=key(n,(2911,-400),(2924,100),(2947,540),(2968,820),(2980,690),(3030,446),(3066,197))
    box(c,0,0,1280,540,wash((0,descent-300),(0,descent+265),0x08070D,0x252228,0x989596,MILK))
    # Faint dye clouds and pinpricks travel down as the camera tilts upward.
    rng=Random(1987)
    for j in range(52):
        x=rng.uniform(-64,1340)
        y=descent-rng.uniform(-350,748)
        dot(c,x,y,1,1,MILK,rng.uniform(69,224))
        if j<18:
            glow(c,x,y,168+rng.random()*118,0xACA5A6,12)
    if n<2957:
        h=key(n,(2910,700),(2927,196),(2943,255),(2957,246))
        s=key(n,(2911,1.2),(2933,.38),(2950,.11))
        with place(c,640,h,s,6*sin(n*.21)):
            twig(c,[(0,0),(-5,66),(18,159),(-4,496)],29,0xFF7042,971)
            glow(c,0,0,88,0xFFA648,191)
            dot(c,0,0,9,20,0xFFF1DC)
            for i in range(7):
                with place(c,0,0,.45,(i-3)*28):
                    twig(c,[(0,42),(7,70),(0,96)],17,0xEC4641,i)
    _burst(c,n,2956,635,214,483,0xFF796B,39,24)
    if 2956<n<2976:
        u=(n-2956)/20
        pulse=sin(pi*u)**1.45
        glow(c,635,237,135*pulse,0xFC9655,pulse*118)
        with place(c,635,237,pulse):
            for i in range(17):
                with place(c,0,0,.67+.33*sin(16*i)**2,21*i+7*sin(i)):
                    brush(c,"0 0/-8 -15 -6 -81 1 -116/8 -95 1 -22 14 -8",
                          wash((0,0),(0,-113),0xFF946D,MILK),a=pulse*248)
            dot(c,0,0,12,13,0xFFE580,242*pulse)
    fireworks=[
        (2982,123,174,164,0xFFC589),(2991,695,271,183,0x89FFE1),
        (2983,308,411,91,0xFFDD94),(2991,1070,231,192,0xDEA5FF),
        (2989,835,44,125,0xFFB293),(3004,467,155,132,0xF9979F),
        (3014,1142,78,91,0xFFEDCE),(3015,185,38,192,0x77EAC5),
        (3022,867,197,143,0xFFB1C0),(3040,763,42,198,0xFF8184),(3027,729,235,89,0xFFD17B),
        (3043,266,18,181,0x91FFE1),(3053,1053,139,109,0xAEFFFB),(3055,74,20,128,0xEE79B2)]
    for j,(start,x,y,r,rgb) in enumerate(fireworks):
        if start-12<n<start:
            line(c,x,y+(start-n)*44,x+5,y+(start-n)*44+27,1.8,rgb,183)
        _burst(c,n,start,x,y,r,rgb,j+21,38)
    if n>=3001:
        base=key(n,(3001,553),(3031,467),(3066,391))
        for i in range(12):
            x=i*119
            y=base-57+57*sin(i*3.1)
            with place(c,x,y,1.03+sin(i*4)*.31):
                brush(c,"-206 179/-120 81 -43 33 -37 18/-24 9 0 -23 17 0/73 36 115 102 187 157",
                      wash((0,0),(0,112),0x877F85,MILK),a=126)
            glow(c,x,y+65,156,MILK,134)
        for j in range(92):
            px=1260*(j*.618%1)
            py=base+61*sin(j*13)+13*sin(n*.31+j)
            dot(c,px,py,1.4,3.2,0xFFA539 if j%2 else 0xE03525,165)
            if j<20:
                glow(c,px,py,16,0xFFB948,118)
        for j in range(68):
            x=rng.uniform(-60,1350)
            y=base+rng.randrange(0,110)+42*sin(x*.008)
            glow(c,x,y,rng.uniform(64,127),0xE8E4E5,154)
            if j%4==1:
                glow(c,x,y,56,0xFF7A86,157)
            with place(c,x,y,rng.uniform(.26,1.16)):
                for side in (-1,1):
                    twig(c,[(0,0),(side*21,14),(side*37,17)],12,0x413E44,j,179)
                box(c,-21,15,42,19,0x888178,152)
                box(c,-13,19,4,8,0xFFE480)
        if n>=3031:
            for k in range(2):
                for j in range(25):
                    u=j/24
                    x=1110+310*k-u*(n-3031)*32
                    y=base+90-u*445+50*sin(8*u)
                    bloom(c,x,y,14+u*89,0x17131C,30*j+k,70)


def draw(c,n):
    if n>=2911:
        _night(c,n)
        return
    if n<2876:
        _coil(c,n)
    if n>=2856:
        if n>=2876:
            box(c,0,0,1280,540,0xFFB158)
        for i,(x,y,at) in enumerate([(141,318,2856),(1168,165,2858),(655,230,2866),
                                    (821,386,2871),(465,221,2873),(648,237,2878)]):
            if n>at:
                _flash(c,x,y,(n-at)*(32 if i<5 else 102),77+i*13)
        if n>2893:
            glow(c,649,240,(n-2893)*113,MILK,255)
            box(c,0,0,1280,540,MILK,255*key(n,(2894,0),(2910,1)))
