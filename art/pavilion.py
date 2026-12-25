#!/usr/bin/env python3
"""The front page's drawing: an open pavilion still being built. Four posts, a roof half laid, people at work, daylight between the posts.
python3 art/pavilion.py -> writes the two compositions (wide, narrow) between the markers in index.html and km/index.html,
and the inner pages' drawings into theirs.
Each shape's own attributes are the finished still picture. Nothing moves by itself: the light leans only when the viewer moves
the pointer or scrolls (scene.js), and never under reduced motion. Colors that change at night are CSS variables (look.css)."""
import math, pathlib, random, re, sys
ROOT=pathlib.Path(__file__).resolve().parent.parent
n=lambda v:f"{v:.1f}".rstrip('0').rstrip('.')
def g(x,y,body,s=1,cls='',flip=False,rot=0,k=None):
    t=f"translate({n(x)} {n(y)})"+(f" rotate({rot})" if rot else '')+(f" scale({'-' if flip else ''}{s} {s})" if s!=1 or flip else '')
    if cls: body=f'<g class="{cls}"'+(f' style="--k:{k}"' if k is not None else '')+f'>{body}</g>'
    return f'<g transform="{t}">{body}</g>'
def P(d,fill='none',**k): return f'<path d="{d}" fill="{fill}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def L(d,c,w,**k): return P(d,'none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)
def C(x,y,r,f,**k): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def R(x,y,w,h,f,rx=0,**k): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"'+(f' rx="{rx}"' if rx else '')+f' fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
SK,SK2='#b87346','#94552f'
def head(kind,skin=SK,sk2=SK2):
    "profile facing right, neck at 0,0, about 84 high"
    h=P("M-12 8L-10 -20H16L15 10C6 16 -6 15 -12 8Z",sk2)
    h+=P("M-24 -44C-26 -72 -8 -84 10 -82C30 -80 36 -66 35 -52C36 -47 41 -42 42 -38C42 -35 37 -35 36 -33C37 -29 36 -27 35 -25C36 -17 30 -11 20 -11C2 -10 -20 -20 -24 -44Z",skin)
    h+=L("M36 -58C35 -52 41 -44 42 -38",'var(--rim)',2.2,opacity='.75')
    ink='#2b1410'
    if kind=='mother':
        h+=C(-33,-62,17,'#2a1722')+L("M-42 -70Q-34 -78 -25 -73",'#7b4a63',2.2,opacity='.8')
        h+=P("M-27 -30C-40 -70 -14 -94 14 -89C31 -86 37 -74 35 -61C24 -72 12 -71 4 -63C2 -52 -3 -46 -6 -38C-11 -26 -20 -20 -27 -30Z",'#2a1722')+L("M-18 -64C-12 -78 2 -84 15 -82",'#7b4a63',2.4,opacity='.8')
        h+=C(-6,-29,3,'#f2b22c')
    elif kind=='girl':
        h+=P("M-24 -44C-40 -46 -50 -34 -46 -14C-34 -14 -26 -22 -22 -34Z",'#2a1722')+C(-24,-42,5.5,'#e4572e')
        h+=P("M-26 -36C-36 -70 -14 -94 14 -89C31 -86 38 -72 36 -57C28 -62 18 -64 6 -61C2 -52 -4 -48 -6 -42C-12 -34 -20 -30 -26 -36Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    elif kind=='boy':
        h+=P("M-24 -34C-36 -70 -14 -93 14 -89C31 -86 38 -74 36 -62C28 -68 16 -70 6 -65C3 -56 -3 -52 -6 -46C-9 -38 -16 -34 -24 -34Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    else:
        h+=P("M-26 -34C-34 -68 -12 -92 14 -87C28 -84 34 -76 34 -67C24 -74 12 -72 4 -66C2 -56 -4 -52 -6 -44C-10 -34 -18 -30 -26 -34Z",'#f1ece6')+L("M-20 -62C-14 -74 -2 -80 12 -80",'#fff',2,opacity='.9')+L("M-22 -44C-18 -40 -12 -40 -8 -44",'#cfc4ba',1.6)
        h+=L("M26 -36C29 -34 31 -33 34 -34",sk2,1.3,opacity='.7')
    h+=L("M20 -47Q25.5 -42.5 31 -47",ink,2.4)+L("M18 -56Q25 -60 31.5 -56.5",'#cfc4ba' if kind=='elder' else ink,2.4)
    h+=L("M35 -27C31 -21.5 26 -21.5 21 -26",'#7a2f1c',2.4)+C(22,-34,5.5,'#e4572e',opacity='.22')
    return h+P("M-7 -48C-13 -50 -14 -36 -6 -34Z",skin)+L("M-8 -45C-11 -44 -10 -39 -7 -38",sk2,1.6)

TOR="M-50 -34C-58 -84 -52 -128 -24 -148C-6 -158 22 -154 34 -134C46 -112 44 -72 40 -40C14 -30 -24 -28 -50 -34Z"
def torso(c,sh): return P(TOR,c)+P("M-50 -34C-58 -84 -52 -128 -24 -148C-34 -118 -34 -70 -18 -31C-30 -30 -42 -31 -50 -34Z",sh,opacity='.5')+L("M30 -139C44 -116 44 -76 40 -44",'var(--rim)',3,opacity='.8')

def cup(x,y,s=1): return g(x,y,P("M-11 -22H11L8 0H-8Z",'#eaf6f4',opacity='.95')+P("M-10 -16H10L8 0H-8Z",'#c9772b')+L("M-7 -18L-5.5 -3",'#fff',2,opacity='.7'),s)
def man():
    "standing, facing right; the open hand is at 104,-186"
    o=P("M-34 0C-34 -9 -22 -10 -14 -9C-6 -7 -2 -4 -2 0Z",SK2)+P("M4 0C4 -9 16 -10 24 -9C32 -7 38 -4 38 0Z",SK)
    o+=P("M-38 -112C-40 -70 -34 -36 -28 -8H-8C-4 -36 0 -60 2 -76C6 -50 8 -28 10 -8H30C36 -40 40 -76 36 -112Z",'#34406b')+P("M-38 -112C-40 -70 -34 -36 -28 -8H-16C-22 -40 -24 -76 -20 -112Z",'#27315a')
    o+=g(0,-80,torso('#2f9aa0','#1f7a80'))+g(4,-230,head('boy'),rot=3)
    o+=L("M-10 -204C-22 -184 -26 -162 -20 -146",'#1f7a80',24)+L("M-20 -142L-14 -122",SK2,13)+C(-13,-118,8.5,SK2)
    return o+L("M-4 -200C2 -182 14 -172 34 -168",'#2f9aa0',30)+L("M40 -168C60 -168 80 -176 94 -184",SK,14)+P("M88 -192C96 -196 108 -196 112 -190C114 -184 108 -178 100 -178C92 -178 86 -182 88 -192Z",SK)

W1,W2,W3='var(--w1)','var(--w2)','var(--w3)'      # timber: lit, plain, shaded
CREAM,OX,OX2='#f6ead2','#8c2f2b','#6d211f'

def palm(x,y,s,t=150):
    "a sugar palm, far off"
    o=L(f"M0 0C4 -{t*.4:.0f} -3 -{t*.7:.0f} 0 -{t}",'var(--far2)',7)
    for a in range(-170,-5,20):
        r=math.radians(a); o+=L(f"M0 -{t}L{n(34*math.cos(r))} {n(-t+30*math.sin(r))}",'var(--far)',5)
    return g(x,y,o+C(0,-t,15,'var(--far)'),s)
def field(W,H,y):
    o=P(f"M0 {y-70}C{n(W*.16)} {y-104} {n(W*.3)} {y-96} {n(W*.46)} {y-74}S{n(W*.8)} {y-118} {W} {y-84}V{H}H0Z",'var(--h1)')
    o+=P(f"M0 {y-34}C{n(W*.2)} {y-52} {n(W*.4)} {y-20} {n(W*.62)} {y-32}S{n(W*.9)} {y-48} {W} {y-30}V{H}H0Z",'var(--h2)')
    return o+P(f"M0 {y}C{n(W*.25)} {y-10} {n(W*.56)} {y+6} {W} {y-4}V{H}H0Z",'var(--y1)')+P(f"M0 {n(y+(H-y)*.6)}C{n(W*.3)} {n(y+(H-y)*.42)} {n(W*.7)} {n(y+(H-y)*.74)} {W} {n(y+(H-y)*.5)}V{H}H0Z",'var(--y2)')
def shade(x,y,rx,ry): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="var(--shade)"/>'
def tuft(x,y,s=1): return g(x,y,L("M0 0C-2 -10 -8 -14 -12 -16M2 0C2 -12 4 -18 6 -22M5 0C8 -8 12 -10 17 -11",'var(--h2)',3.4),s)

def ladder(h):
    "leaning to the right; 0,0 its left foot"
    o=L(f"M0 0L34 -{h}M42 0L76 -{h}",W3,7)
    return o+''.join(L(f"M{n(34*k/h)} -{k}L{n(42+34*k/h)} -{k}",W2,6) for k in range(24,h-10,30))
def tile(c=OX): return R(-15,-20,30,24,c,3)+R(-15,-1,30,5,OX2,2)
def worker(kind,c,sh,trouser,tsh,arm):
    "standing, facing right, hands where `arm` says"
    o=P("M-34 0C-34 -9 -22 -10 -14 -9C-6 -7 -2 -4 -2 0Z",SK2)+P("M4 0C4 -9 16 -10 24 -9C32 -7 38 -4 38 0Z",SK)
    if kind=='mother':                     # a long wrapped skirt
        o+=P("M-36 -112C-42 -70 -38 -34 -34 -8H32C38 -40 42 -76 36 -112Z",trouser)+P("M-36 -112C-42 -70 -38 -34 -34 -8H-16C-24 -44 -24 -80 -18 -112Z",tsh)+R(-35,-26,68,7,'#f2b22c',2,opacity='.75')
    else: o+=P("M-38 -112C-40 -70 -34 -36 -28 -8H-8C-4 -36 0 -60 2 -76C6 -50 8 -28 10 -8H30C36 -40 40 -76 36 -112Z",trouser)+P("M-38 -112C-40 -70 -34 -36 -28 -8H-16C-22 -40 -24 -76 -20 -112Z",tsh)
    o+=g(0,-80,torso(c,sh))+g(4,-230,head(kind),rot=arm.get('nod',3))
    (ex,ey),(hx,hy)=arm['e'],arm['h']
    if 'b' in arm: (bx,by)=arm['b']; o=L(f"M6 -200L{bx} {by}",sh,22)+L(f"M{n(6+(bx-6)*.8)} {n(-200+(by+200)*.8)}L{bx} {by}",SK2,12)+o
    return o+L(f"M-4 -200Q{n(ex*.6)} {n(ey-4)} {ex} {ey}",c,28)+L(f"M{ex} {ey}L{hx} {hy}",SK,13)+C(hx,hy,8.5,SK)
def krama(x,y): return P(f"M{x-24} {y-6}C{x-8} {y+6} {x+14} {y+4} {x+24} {y-8}L{x+27} {y+4}C{x+12} {y+17} {x-12} {y+18} {x-26} {y+7}Z",'#f7f1e4')+L(f"M{x-16} {y}l3 11M{x-3} {y+3}l1 12M{x+10} {y+1}l3 11M{x-24} {y+3}C{x-8} {y+13} {x+12} {y+11} {x+25} {y}",OX,2.4)
def sitter(kind,c,sh,skirt,ssh):
    "on a low stool, facing right, a page in the hands"
    o=R(-36,-40,60,9,W2,3)+L("M-26 -32V0M14 -32V0",W3,7)
    o+=L("M-4 -58H48",skirt,38)+L("M54 -54V-14",skirt,28)+L("M40 -30V-14M66 -40V-14",ssh,3,opacity='.6')+P("M42 0C42 -10 56 -12 64 -10C74 -8 80 -4 80 0Z",SK)
    o+=g(0,-36,torso(c,sh))+g(4,-186,head(kind),rot=9)
    return o
def page(): return g(0,0,P("M-22 -30L16 -34L22 6L-16 10Z",'#fffdf6')+L("M-13 -22L10 -24.500M-12 -14L12 -16.500M-10 -6L8 -8",'#a89f90',2.2))
def readers():
    "a grandmother and a girl, one page between them"
    o=shade(20,2,120,11)
    o+=sitter('elder','#6f8fc4','#4f6da3',OX,OX2)
    girl=worker('girl','#f2b84b','#cf9431','#3f6f73','#2c5458',{'e':(28,-158),'h':(56,-150),'nod':10})
    o+=g(158,0,girl,.7,flip=True)
    o+=g(96,-104,page())+L("M-6 -154Q8 -122 34 -112",'#6f8fc4',28)+L("M38 -111L78 -104",SK,13)+C(80,-104,8.5,SK)
    return o
def planer():
    "a man planing a beam on two trestles"
    tr=lambda x: L(f"M{x-16} 0L{x} -62L{x+16} 0M{x-9} -26H{x+9}",W3,7)
    o=shade(60,3,190,12)+tr(-70)+tr(190)
    o+=g(6,0,worker('boy','#e9e4d8','#c3baa7','#46587f','#34436a',{'e':(44,-140),'h':(78,-106),'b':(56,-100),'nod':12}),rot=5)
    o+=R(-120,-84,360,22,W1,3)+R(-120,-68,360,7,W3,2,opacity='.55')+L("M-100 -78H40M120 -78H226",W2,2)
    o+=P("M62 -84V-98C62 -104 70 -104 74 -100L112 -96V-84Z",'#6b4128')+R(56,-88,62,7,'#8f5636',2)+C(80,-104,8.5,SK)
    # shavings
    return o+L("M126 -88c8 -12 18 -4 12 3s-14 0 -8 -6M150 -90c6 -9 14 -3 9 2",'#f3d7a0',3)+L("M40 -2c8 -10 18 -3 12 2M104 0c6 -9 14 -3 9 2M-20 0c6 -9 14 -3 9 2",'#f3d7a0',3)

def pavilion(k):
    """0,0 is the middle of the front of the floor; about 640 wide, 470 tall. The middle stays empty."""
    fy,by=0,-44                              # front and back edge of the floor
    fx,bx,ey=(-270,270),(-206,206),-304      # posts, and the beam's height
    o=shade(0,54,350,18)
    # the floor: a low base, its boards seen from a little above
    o+=P(f"M-316 8L-250 {by}H250L316 8Z",W1)+''.join(L(f"M{n(-316+i*63.2)} 8L{n(-250+i*50)} {by}",W2,1.6,opacity='.8') for i in range(1,10))
    o+=R(-318,8,636,14,W2,3)+R(-306,22,612,30,'var(--stone)')+''.join(L(f"M{x} 24V50",'var(--stone2)',2) for x in range(-240,300,78))+L("M-304 37H304",'var(--stone2)',2)
    o+=R(-60,30,120,12,'var(--stone1)',3)+R(-74,42,148,13,'var(--stone1)',3)+L("M-60 42H60",'var(--stone2)',2)
    # daylight on the floor: what falls between the open rafters. It leans with the viewer.
    o+=f'<clipPath id="fl{k}"><path d="M-316 8L-250 {by}H250L316 8Z"/></clipPath><g clip-path="url(#fl{k})"><g class="lean floor">'+''.join(P(f"M{x} 10L{x+30} {by-2}H{x+56}L{x+34} 10Z",'var(--lite)',opacity='.75') for x in range(-250,120,62))+'</g></g>'
    # back posts and beam
    for x in bx: o+=R(x-8,ey+22,16,by-ey-22,W3)+R(x-12,by-8,24,8,'var(--stone2)',2)
    o+=R(bx[0]-20,ey+16,bx[1]-bx[0]+40,12,W3,2)
    # the shafts, from the open roof to the floor
    o+=f'<g class="lean shafts">'+''.join(P(f"M{x} {ey+20}H{x+27}L{x+93} -14H{x+58}Z",f'url(#sh{k})') for x in range(-248,60,62))+'</g>'
    # front posts
    for x in fx: o+=R(x-11,ey+12,22,fy-ey-12,W2)+R(x-11,ey+12,7,fy-ey-12,W1)+R(x-17,-14,34,16,'var(--stone1)',3)+P(f"M{x-11} {ey+60}L{x-44 if x>0 else x+44} {ey+14}H{x-30 if x>0 else x+30}L{x} {ey+40}Z",W3)
    for x in (fx[0]+34,fx[1]-34): o+=g(x,ey+16,lamp(k),.9)
    # the roof: rafters, open on the left, tiles laid from the right
    rl,rr,ry=-140,140,-452; el,er=-336,336; m=15
    o+=''.join(L(f"M{n(rl+(rr-rl)*i/m)} {ry}L{n(el+(er-el)*i/m)} {ey+6}",W2 if i%2 else W3,8) for i in range(m+1))
    row=lambda t:(rl+(el-rl)*t, rr+(er-rr)*t, ry+(ey+2-ry)*t)
    o+=''.join(L(f"M{n(row(t)[0])} {n(row(t)[2])}H{n(row(t)[1])}",W1,4.5) for t in (.2,.4,.6,.8))
    o+=f'<clipPath id="rf{k}"><path d="M{rl} {ry-6}H{rr+6}L{er+10} {ey+14}H{el}Z"/></clipPath><g clip-path="url(#rf{k})">'
    N=9
    for q in range(N-1,-1,-1):               # rows of tiles, the lowest laid first; each row starts a little further right
        a,b,y0=row(q/N); a2,b2,y1=row((q+1)/N); st=.50+.045*(N-1-q)
        c=int(9+q*.7); xs=a+(b-a)*st; xe=0
        cell=(b2+14-(a2+(b2-a2)*st))/c; x0=a2+(b2-a2)*st
        for i in range(c): o+=P(f"M{n(x0+i*cell)} {n(y0-2)}h{n(cell+.6)}V{n(y1)}q{n(-cell/2)} 9 {n(-cell)} 0Z",('var(--t1)','var(--t2)','var(--t1)','var(--t3)')[(i*3+q*2)%4])
    o+='</g>'+L(f"M{rr+4} {ry}L{er+4} {ey+6}",W1,7)
    o+=R(rl-12,ry-10,rr-rl+24,13,W1,4)+L(f"M{rl-12} {ry-6}C{rl-30} {ry-8} {rl-38} {ry-22} {rl-36} {ry-36}M{rr+12} {ry-6}C{rr+30} {ry-8} {rr+38} {ry-22} {rr+36} {ry-36}",W1,9)
    o+=R(el-4,ey,er-el+8,15,W1,4)+R(el-4,ey+10,er-el+8,5,W3,2,opacity='.7')
    return o
def lamp(k): return L("M0 0V14",W3,2)+C(0,30,58,f'url(#lg{k})',**{'class':'lit'})+P("M-9 18H9L12 44H-12Z",'var(--glass)')+R(-12,14,24,5,'#4b3a33',2)+R(-14,43,28,6,'#4b3a33',2)+L("M0 40V32",'#f2b22c',4)
def crew():
    "on the floor and the ladder, to the right of the middle: one hands a tile up, one lays it"
    o=g(120,10,ladder(300))
    man=worker('boy','#2f9aa0','#1f7a80','#46587f','#34436a',{'e':(44,-226),'h':(74,-276),'b':(60,-190),'nod':-8})
    o+=g(196,-112,man+krama(2,-222),.8,flip=True)
    o+=g(134,-350,tile('#b4453a'),.9)
    wo=worker('mother','#d9774a','#b25a33','#4a5a8c','#394775',{'e':(34,-214),'h':(66,-244),'b':(58,-226),'nod':-10})
    o+=g(62,2,wo+g(74,-252,tile('#a83c34')),.8)
    # a stack still to go
    return o+g(258,0,''.join(g(0,-i*8,R(-24,-8,48,8,('#a83c34','#8c2f2b')[i%2],2)) for i in range(6)))+g(250,-48,R(-24,-8,48,8,'#b4453a',2))

def defs(k): return f'<defs><linearGradient id="sky{k}" x2="0" y2="1"><stop stop-color="var(--k1)"/><stop offset=".8" stop-color="var(--k2)"/></linearGradient><linearGradient id="sh{k}" x2="0" y2="1"><stop stop-color="var(--ray)" stop-opacity=".55"/><stop offset="1" stop-color="var(--ray)" stop-opacity=".08"/></linearGradient><radialGradient id="lg{k}"><stop stop-color="#ffc861" stop-opacity=".7"/><stop offset="1" stop-color="#ffc861" stop-opacity="0"/></radialGradient></defs>'
def stars(W,y0,y1,k):
    r=random.Random(k); return '<g class="stars" fill="#fff">'+''.join(C(r.randint(8,W-8),r.randint(y0,y1),r.uniform(.8,1.7),'#fff') for _ in range(int(W/24)))+'</g>'
def cloud(x,y,w): return g(x,y,P(f"M{-w/2} 0C{n(-w*.4)} -10 {n(-w*.24)} -9 {n(-w*.18)} -15C{n(-w*.06)} -28 {n(w*.1)} -24 {n(w*.15)} -12C{n(w*.27)} -15 {n(w*.42)} -8 {w/2} 0Z",'var(--cloud)'))
def swallow(x,y,s=1): return g(x,y,P("M0 0C-8 -8 -16 -8 -22 -4C-14 -3 -8 2 -2 6C6 2 14 -4 24 -2C16 -8 8 -6 0 0Z",'var(--far2)'),s)

def wide():
    k='w'; W,H,y=1280,720,600; o=defs(k)+R(0,0,W,H,f'url(#sky{k})')+stars(W,420,500,3)
    o+=cloud(330,486,170)+cloud(620,452,110)+field(W,H,y)+palm(70,y-40,.9)+palm(118,y-34,.62)+palm(1236,y-36,.8)+palm(560,y-40,.6)
    o+=swallow(600,150)+swallow(640,176,.7)
    o+=g(886,y,pavilion(k)+crew())
    return o+g(186,684,planer(),.86)+g(476,694,readers(),.86)+tuft(60,650)+tuft(700,690,1.1)+tuft(1210,690)
def narrow():
    k='n'; W,H,y=440,560,402; o=defs(k)+R(0,0,W,H,f'url(#sky{k})')+stars(W,30,190,5)
    o+=field(W,H,y)+palm(26,y-34,.62)+palm(424,y-30,.5)+swallow(66,82,.7)+swallow(92,98,.5)
    o+=g(222,y,pavilion(k)+crew(),.63)
    return o+g(120,540,readers(),.66)+tuft(300,520,.9)+tuft(400,544,.8)

# ---- the smaller drawings, 420x280, in the same light
def spot(k,b): return f'<svg class="spot" viewBox="0 0 420 280" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{defs(k)}{b}</svg>'
def boards(y): return R(0,y,420,280-y,W1)+''.join(L(f"M{n(210+(i-5)*70)} 280L{n(210+(i-5)*52)} {y}",W2,1.8,opacity='.8') for i in range(11))
def patch(y): return '<g class="lean floor">'+''.join(P(f"M{x} 280L{x+44} {y}H{x+78}L{x+44} 280Z",'var(--lite)',opacity='.7') for x in (20,120,220,320))+'</g>'
def pillars():
    k='p'; o=R(0,0,420,280,f'url(#sky{k})')+P("M0 206C80 178 150 186 220 198S360 176 420 190V280H0Z",'var(--h1)')+P("M0 226C90 210 190 232 420 214V280H0Z",'var(--h2)')+R(0,240,420,40,'var(--y1)')
    o+=f'<g class="lean shafts">'+''.join(P(f"M{x} 60H{x+30}L{x+84} 236H{x+48}Z",f'url(#sh{k})') for x in (70,150,230,310))+'</g>'
    for x in (100,210,320): o+=R(x-13,64,26,168,W2)+R(x-13,64,9,168,W1)+R(x-20,226,40,14,'var(--stone1)',3)+P(f"M{x-13} 112L{x-40} 66H{x+40}L{x+13} 112V96L{x+24} 74H{x-24}L{x-13} 96Z",W3)
    return spot(k,o+R(40,44,340,22,W1,4)+R(40,59,340,7,W3,3,opacity='.7')+R(34,238,352,16,'var(--stone)',3)+tuft(60,262)+tuft(372,264,.9))
def plan():
    k='q'; o=boards(0)+patch(0)
    o+=g(210,140,R(-140,-92,280,184,'var(--shade)',4)+R(-146,-100,280,184,'var(--sheet)',4)+L("M-90 -4L-46 -58H34L78 -4ZM-46 -58L-52 -70M34 -58L40 -70M-74 -4V50M62 -4V50M-40 -4V50M28 -4V50M-96 50H84M-104 60H92",'var(--draw)',3)+L("M-62 -20H50M-52 -34H40M-30 -58L-52 -4M-6 -58L-10 -4M18 -58L34 -4",'var(--draw)',1.6,opacity='.7')+L("M-96 72H84M-96 67V77M84 67V77",OX,2),rot=-4)
    o+=g(326,196,P("M-54 30L54 30L54 -58Z M-10 14L38 14L38 -26Z",'#f2b84b',fill_rule='evenodd'),rot=-8)
    return spot(k,o+g(88,232,R(-60,-5,104,10,'#8c2f2b',2)+P("M44 -5L62 0L44 5Z",'#f1d3a0')+R(-66,-5,10,10,'#d9a5a0',2),rot=-24)+g(364,62,cup(0,0,1.5)))
def letters():
    k='r'; o=boards(0)+patch(0)
    env=lambda c,d: R(-92,-58,184,116,c,5)+L("M-90 -56L0 14L90 -56",d,3)
    o+=g(204,168,R(-92,-52,184,116,'var(--shade)',6))+g(196,160,env('#e4d3b4','#c5ae86'),rot=7)+g(206,150,env('#f3ead8','#cbb892'),rot=-6)+g(200,140,env('var(--sheet)','#cbb892'),rot=2)
    o+=g(200,140,L("M-92 12H92M-30 -58V58",OX,7)+P("M-30 12C-60 -10 -66 22 -30 12C-8 -14 4 14 -30 12Z",'#a83c34')+L("M-30 12L-44 40M-30 12L-14 38",OX,6),rot=2)
    return spot(k,o+g(352,84,cup(0,0,1.7))+g(350,236,R(-50,-5,92,9,'#46587f',2)+P("M42 -5L58 -.5L42 4Z",'#f1d3a0'),rot=-38))
def foot():
    k='f'; W,H,y=1280,250,166
    return f'<svg class="scene foot" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{defs(k)}'+field(W,H,y)+''.join(palm(x,y-30,q,120) for x,q in ((150,.8),(196,.58),(560,.5),(780,.62),(1090,.82),(1150,.6)))+swallow(660,54,.8)+swallow(690,70,.55)+tuft(420,212)+tuft(900,226)+'</svg>'

def svg(k,w,h,b): return f'<svg class="scene {k}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{b}</svg>'
def art(): return svg('wide',1280,720,wide())+svg('narrow',440,560,narrow())
# ---- the inner pages' own drawings, 640x440
def pane(k,b): return f'<svg class="pic" viewBox="0 0 640 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{defs(k)}{b}</svg>'
def sky(k,y): return R(0,0,640,440,f'url(#sky{k})')+stars(640,20,y-120,9)+field(640,440,y)
def sheet(): return R(-118,-78,236,156,'var(--sheet)',4)+L("M-74 -2L-38 -46H30L66 -2ZM-38 -46L-43 -56M30 -46L35 -56M-60 -2V44M52 -2V44M-32 -2V44M24 -2V44M-80 44H72M-86 52H78",'var(--draw)',3)+L("M-51 -16H43M-43 -28H35M-24 -46L-42 -2M-4 -46L-6 -2M16 -46L28 -2",'var(--draw)',1.6,opacity='.7')+L("M-80 64H72M-80 59V69M72 59V69",OX,2)
def frame_():
    "the plan pinned up between two posts, and two people looking from it to the work"
    k='a'; o=sky(k,330)+palm(40,296,.8)+palm(606,300,.62)
    o+=f'<g class="lean shafts">'+''.join(P(f"M{x} 40H{x+34}L{x+104} 360H{x+60}Z",f'url(#sh{k})') for x in (120,210,300,390,480))+'</g>'
    for x in (96,544): o+=R(x-14,40,28,332,W2)+R(x-14,40,10,332,W1)+R(x-22,364,44,18,'var(--stone1)',3)+P(f"M{x-14} 104L{x-50} 44H{x+50}L{x+14} 104V86L{x+30} 54H{x-30}L{x-14} 86Z",W3)
    o+=R(20,20,600,26,W1,4)+R(20,38,600,8,W3,3,opacity='.7')+shade(320,404,230,13)
    o+=L("M226 46V92M414 46V92",W3,3)+g(320,166,R(-134,-82,268,10,W1,4)+R(-112,-66,236,156,'var(--shade)',4)+sheet())
    lady=worker('mother','#d9774a','#b25a33','#4a5a8c','#394775',{'e':(40,-168),'h':(84,-196),'nod':-6})
    man=worker('boy','#2f9aa0','#1f7a80','#46587f','#34436a',{'e':(36,-150),'h':(50,-112),'nod':-8})
    return pane(k,o+g(172,408,lady,.86)+g(478,410,man+krama(2,-222),.88,flip=True)+tuft(40,416)+tuft(596,420,.9))
def boards2(): return R(0,0,640,440,W1)+''.join(L(f"M{n(320+(i-6)*86)} 440L{n(320+(i-6)*66)} 0",W2,2,opacity='.8') for i in range(13))+'<g class="lean floor">'+''.join(P(f"M{x} 440L{x+80} 0H{x+134}L{x+80} 440Z",'var(--lite)',opacity='.7') for x in (-20,130,280,430,580))+'</g>'
def five():
    "five letters laid out on the floor, one of them open"
    k='e'; env=lambda c,d: R(-84,-52,168,104,c,5)+L("M-82 -50L0 12L82 -50",d,3)
    seal=C(0,8,11,'#a83c34')+C(-3,5,3,'#d06a5c')
    o=boards2()
    for x,y,a,c,d in ((150,104,-11,'#e4d3b4','#c5ae86'),(356,86,5,'#f3ead8','#cbb892'),(132,262,7,'#f3ead8','#cbb892'),(520,196,10,'#e4d3b4','#c5ae86')): o+=g(x+5,y+9,R(-84,-52,168,104,'var(--shade)',6),rot=a)+g(x,y,env(c,d)+seal,rot=a)
    o+=g(347,286,R(-104,-118,208,222,'var(--shade)',4),rot=-3)+g(340,276,R(-104,-118,208,222,'var(--sheet)',4)+L("M-78 -86H-16M-78 -58H76M-78 -36H64M-78 -14H78M-78 8H58M-78 30H72M-78 52H20",'#a89f90',3.4)+L("M22 82c10 -14 18 6 28 -6s14 2 24 -4",'var(--draw)',3),rot=-3)
    return pane(k,o+g(560,356,cup(0,0,2.3))+g(80,388,R(-60,-5,104,10,'#46587f',2)+P("M44 -5L62 -.5L44 5Z",'#f1d3a0'),rot=-18))
def keys():
    "two identical keys on two hooks, side by side"
    k='k'; o=sky(k,344)+palm(66,310,.8)+palm(588,314,.6)
    o+=f'<g class="lean shafts">'+''.join(P(f"M{x} 100H{x+36}L{x+100} 390H{x+58}Z",f'url(#sh{k})') for x in (70,190,310,430))+'</g>'
    o+=R(0,52,640,58,W1)+R(0,98,640,12,W3,opacity='.7')+L("M0 70H210M260 82H470M520 68H640",W2,2.4)
    key=C(0,46,34,'#e0a93a')+C(0,46,17,'var(--k2)')+R(-7,76,14,132,'#e0a93a',4)+R(5,158,28,13,'#e0a93a',2)+R(5,184,20,13,'#e0a93a',2)+L("M-22 30C-14 20 0 17 12 21M-3 84V200",'#f7d98a',4)
    hook=L("M0 -22V-2C0 14 20 14 20 0",'#4b3a33',6)
    for x in (222,418): o+=g(x,100,g(6,-8,key)+hook+C(0,-24,6,'#4b3a33'))
    return pane(k,o+L("M266 206H374",'var(--draw)',3,**{'stroke-dasharray':'2 11'})+tuft(150,410)+tuft(500,416,.9))

# ---- the pages made to be read (reading.css): pictures as files, one for day and one for night, so a letter's own file never changes
def strip(b,k='s',W=1200,H=420): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">{defs(k)}{b}</svg>'
def table(k='s'):
    "the edge of the pavilion: the field behind, two posts, a long low table"
    o=R(0,0,1200,420,f'url(#sky{k})')+stars(1200,20,170,9)+field(1200,420,300)+palm(130,268,.8)+palm(336,264,.5)+palm(1086,266,.9)
    o+=''.join(P(f"M{x} 0H{x+44}L{x+150} 420H{x+86}Z",f'url(#sh{k})') for x in (180,340,500,660,820))
    for x in (252,948): o+=R(x-15,0,30,420,W2)+R(x-15,0,11,420,W1)
    return o+R(0,0,1200,20,W1)+R(0,14,1200,7,W3,opacity='.7')+R(0,340,1200,80,W1)+R(0,340,1200,6,'var(--lite)',opacity='.6')+L("M0 372H420M520 366H1200M80 398H700M800 394H1120",W2,2,opacity='.8')
def rack(m):
    "m letters standing in a small wooden holder: one more in each letter's picture"
    o=shade(0,4,110,9); tone=('#f3ead8','#e4d3b4')
    for i in range(m-1,-1,-1):
        o+=g(-6+i*17,-20-i*9,R(-74,-104,148,100,tone[i%2],5)+R(-74,-104,148,100,'var(--shade)',5,opacity='.35' if i else '0')+L("M-72 -102L0 -44L72 -102",'#c5ae86',3)+(C(0,-42,11,'#a83c34')+C(-3,-45,3,'#d06a5c') if not i else ''),rot=-3+i*2)
    return o+R(-92,-34,184,34,W2,5)+R(-92,-34,184,8,W1,4)
def seedling(): return shade(0,3,54,8)+P("M-34 -56H34L26 0H-26Z",'#b9603c')+R(-40,-66,80,16,'#cf7650',4)+P("M-22 -56H-6L-8 0H-22Z",'#8f4529',opacity='.4')+L("M0 -66C-2 -92 4 -108 0 -130",'#4f8a4c',5)+P("M0 -124C-34 -128 -46 -152 -44 -166C-18 -166 -2 -150 0 -124Z",'#6bab5c')+P("M0 -112C26 -112 44 -130 46 -148C20 -150 4 -136 0 -112Z",'#83c06d')+L("M-34 -156C-22 -146 -10 -138 -2 -128M38 -140C26 -132 12 -124 4 -116",'#4f8a4c',2)
def tea():
    fl=''.join(g(0,0,P("M0 0C-9 -9 -8 -22 0 -26C8 -22 9 -9 0 0Z",'#fff6ea'),rot=a) for a in range(0,360,72))
    return shade(6,3,96,9)+g(-34,0,cup(0,0,3.6))+R(-80,-88,92,9,'#e6eef2',4)+P("M-58 -88C-56 -100 -12 -100 -10 -88Z",'#cfdbe2')+R(34,-10,86,10,'#cfdbe2',5)+R(48,-4,58,5,'#a9b8c2',2)+g(76,-26,fl+C(0,0,6.5,'#f2b22c'),1.05)
def balance():
    pan=lambda x:L(f"M{x} -150L{x-32} -78M{x} -150L{x+32} -78",'#8d6a2c',2.4)+P(f"M{x-40} -80H{x+40}C{x+34} -56 {x-34} -56 {x-40} -80Z",'#e0a93a')+L(f"M{x-36} -77H{x+36}",'#f7d98a',3)
    return shade(0,3,84,9)+R(-52,-14,104,14,W3,5)+R(-36,-24,72,12,W2,4)+R(-6,-170,12,150,'#e0a93a',4)+L("M-1 -166V-28",'#f7d98a',3)+pan(-84)+pan(84)+L("M-86 -150H86",'#e0a93a',9)+L("M-80 -152H80",'#f7d98a',2.4)+C(0,-150,11,'#c08a2e')+C(0,-178,9,'#e0a93a')
def elephant():
    w=lambda x:C(x,-15,17,W3)+C(x,-15,10,'#e0a93a')+C(x,-15,3.4,W3)
    o=shade(0,3,104,9)+R(-86,-38,172,16,'#2f9aa0',6)+P("M-74 -36V-92C-74 -132 -36 -144 4 -138C16 -160 66 -162 74 -122C80 -96 76 -80 86 -66C90 -60 98 -62 100 -70L108 -66C106 -48 82 -44 72 -62C64 -76 62 -84 58 -92C48 -84 40 -80 34 -80V-36H8V-66H-34V-36Z",'#d69a5c')
    o+=P("M-74 -36V-92C-74 -116 -62 -130 -44 -136C-60 -112 -58 -70 -52 -36Z",'#a8713d',opacity='.5')+P("M8 -134C-8 -124 -10 -96 4 -84C24 -84 36 -104 32 -128C26 -138 16 -140 8 -134Z",'#bd8149')+C(52,-122,4,'#2b1410')+P("M58 -92L74 -84L70 -94Z",'#fffaf0')+L("M-74 -104C-84 -96 -86 -84 -82 -74",'#a8713d',5)
    return o+P("M-46 -139C-30 -144 -10 -143 4 -138L0 -98C-14 -94 -34 -94 -48 -98Z",'#a83c34')+L("M-47 -104C-32 -100 -14 -100 0 -104",'#f2b22c',4)+w(-52)+w(52)
def lamplotus(k='s'):
    pet=lambda a,c,s=1:g(0,0,P("M0 0C-15 -16 -14 -46 0 -62C14 -46 15 -16 0 0Z",c),s,rot=a)
    lotus=pet(-62,'#e58aa8')+pet(62,'#e58aa8')+pet(-34,'#f0a5bd')+pet(34,'#f0a5bd')+pet(0,'#f9c6d4')+pet(-16,'#fbd9e2',.8)+pet(16,'#fbd9e2',.8)
    o=shade(0,3,120,9)+g(-52,-46,lotus,1.05)+P("M-116 -50H12C8 -14 -20 0 -52 0C-84 0 -112 -14 -116 -50Z",'#5f86a8')+P("M-116 -50H12L10 -40H-114Z",'#8fb2cd')+P("M-116 -50C-112 -14 -84 0 -52 0C-84 -8 -96 -26 -98 -50Z",'#41637f',opacity='.5')
    o+=C(92,-92,86,f'url(#lg{k})')+R(66,-10,52,10,W3,4)+P("M56 -34H128C124 -16 110 -10 92 -10C74 -10 60 -16 56 -34Z",'#b9603c')+P("M56 -34H128L138 -44L120 -38H56Z",'#cf7650')
    return o+P("M92 -40C76 -56 82 -76 92 -96C102 -76 108 -56 92 -40Z",'#f2a02c')+P("M92 -42C84 -52 87 -64 92 -76C97 -64 100 -52 92 -42Z",'#ffe9a8')
def letter(m): return strip(table()+g(474,352,rack(m),1.12)+g(734,354,(seedling,tea,balance,elephant,lamplotus)[m-1](),1.12))
def blind():
    "a reed blind let half down between two posts; the light still comes under it"
    k='s'; o=R(0,0,1200,420,f'url(#sky{k})')+stars(1200,20,170,9)+field(1200,420,340)+palm(400,312,.46)+palm(812,314,.5)+palm(120,306,.8)+palm(1100,304,.7)
    o+=''.join(P(f"M{x} 200H{x+44}L{x+110} 420H{x+66}Z",f'url(#sh{k})') for x in (330,450,570,690,810))
    o+=R(292,20,616,196,'#d9b878')+''.join(L(f"M294 {y}H906",'#b98f4e' if i%2 else '#efd6a0',2.6) for i,y in enumerate(range(28,214,8)))
    o+=''.join(L(f"M{x} 20V214",'#8c2f2b',4) for x in (380,600,820))+R(284,206,632,20,'#b98f4e',10)+R(288,208,624,6,'#efd6a0',3)
    o+=L("M600 226V262",'#8c2f2b',4)+C(600,268,8,'#8c2f2b')
    for x in (274,926): o+=R(x-16,0,32,420,W2)+R(x-16,0,12,420,W1)
    return strip(o+R(0,0,1200,24,W1)+R(0,17,1200,8,W3,opacity='.7')+R(0,384,1200,36,W1)+L("M0 400H520M620 404H1200",W2,2)+g(690,388,cup(0,0,2.4)))
def rule():
    "a square, a rule and a string line laid out on the boards: what is agreed before the work starts"
    o=R(0,0,1200,420,W1)+''.join(L(f"M0 {y}H1200",W2,2.4,opacity='.8') for y in (64,142,220,298,376))+L("M210 64V142M760 142V220M420 220V298M930 298V376M560 0V64",W2,2.4,opacity='.8')
    o+=''.join(P(f"M{x} 420L{x+150} 0H{x+214}L{x+74} 420Z",'var(--lite)',opacity='.6') for x in (40,300,560,820,1060))
    sq=P("M0 0H250V44H44V200H0Z",'var(--shade)'); tick=''.join(L(f"M{56+i*16} 2V{14 if i%4 else 22}",'#6b4128',2) for i in range(12))
    o+=g(364,118,g(8,10,sq)+P("M0 0H250V44H44V200H0Z",'#e0a93a')+L("M4 4H246M4 4V196",'#f7d98a',4)+tick,rot=-7)
    o+=g(516,304,g(6,9,R(0,-17,330,34,'var(--shade)',3))+R(0,-17,330,34,'#f3ead8',3)+''.join(L(f"M{12+i*18} -15V{-3 if i%5 else 5}",'#6b4128',2) for i in range(18)),rot=-11)
    o+=L("M660 130C730 96 790 170 850 120",'#2c5a8c',4)+g(866,112,g(4,7,C(0,0,34,'var(--shade)'))+C(0,0,34,'#2f9aa0')+C(0,0,20,'#2c5a8c')+C(0,0,8,'#1f7a80')+L("M-14 -8A16 16 0 0 1 8 -14",'#7fb0dd',3))
    return strip(o+g(700,214,g(3,6,R(-60,-6,120,12,'var(--shade)',3))+R(-60,-6,104,12,'#a83c34',2)+P("M44 -6L64 -.5L44 6Z",'#f1d3a0'),rot=16))
def ground(): return foot().replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"',1)
def look(dark):
    css=(ROOT/'look.css').read_text(); b=re.search(r'\n:root\[data-theme="dark"\] \{(.*?)\n\}' if dark else r'\n:root \{(.*?)\n\}',css,re.S)[1]
    return dict(re.findall(r'(--[\w-]+): ([^;]+);',b))
def still(s,dark):
    "the same drawing with its colors fixed: a picture file cannot read the page's variables"
    v={**look(False),**(look(True) if dark else {})}
    s=re.sub(r'var\((--[\w-]+)\)',lambda m:v[m[1]],s)
    s=s.replace('class="lit"',f'opacity="{v["--lamp"]}"').replace('class="stars"',f'opacity="{v["--star"]}"')
    return re.sub(r' (class|style|aria-hidden|focusable)="[^"]*"','',s)
FILES={**{f'letter-{m}':(lambda m=m:letter(m)) for m in range(1,6)},'privacy':blind,'terms':rule,'ground':ground}
PAGES={('index.html','km/index.html'):lambda:{'scene':art(),'pillars':pillars(),'plan':plan(),'letters':letters(),'foot':foot()},
    ('bodhisattva.html','km/bodhisattva.html'):lambda:{'top':frame_(),'foot':foot()},
    ('letters/index.html','km/letters/index.html'):lambda:{'top':five(),'foot':foot()},
    ('key/index.html','km/key/index.html'):lambda:{'top':keys(),'foot':foot()}}
if __name__=='__main__':
    for files,make in PAGES.items():
        drawings=make()
        for f in files:
            p=ROOT/f; t=p.read_text()
            for k,v in drawings.items():
                t,c=re.subn(rf'(<!-- art:{k} -->).*?(<!-- /art:{k} -->)',lambda m:m[1]+v+m[2],t,flags=re.S)
                if c!=1: sys.exit(f'{f}: {c} markers for {k}')
            p.write_text(t); print(f,sum(map(len,drawings.values())),'characters of drawing')
    for name,make in FILES.items():
        for t in ('day','night'): (ROOT/'art'/f'{name}-{t}.svg').write_text(still(make(),t=='night')+'\n')
    print(len(FILES)*2,'picture files')
