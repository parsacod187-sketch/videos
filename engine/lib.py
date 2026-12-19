import os, json, math, sys, numpy as np, cv2, cairocffi as cairo
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ASSETS=os.environ.get('ASSETS',os.path.join(HERE,'assets'))
import chars2
from chars2 import Puppet2, put2
TL=json.load(open(os.environ.get('STORY_TL',os.path.join(HERE,'timeline_default.json'))))
W,H,FPS=1080,1920,30
shots=TL['shots']; hits=TL['hits']; total=TL['total']; starts=TL['starts']; ends=TL['ends']; BEAT=TL['beat']
def ld(name,size): return cv2.resize(cv2.imread(f'{ASSETS}/{name}.png'),size,interpolation=cv2.INTER_CUBIC).astype(np.float32)/255.
GR={'day':[1,1,1],'dawn':[0.86,0.95,1.06],'dusk':[0.72,0.64,0.88],'night':[0.80,0.52,0.36]}
_STREET0=ld('street',(3413,1920)); _SC={}
def street(g,camx):
    if g not in _SC: _SC[g]=np.clip(_STREET0*np.array(GR[g],np.float32),0,1)
    x=int(round(max(0,min(camx,3413-W)))); return _SC[g][:,x:x+W].copy()
_PL={n:ld(n,(W,H)) for n in ['belfry','chamber','hills','plate']}
_BC={}
def plate(n,g='day'):
    k=(n,g)
    if k not in _BC: _BC[k]=np.clip(_PL[n]*np.array(GR[g],np.float32),0,1)
    return _BC[k].copy()
def rgba(n): 
    im=cv2.imread(f'{ASSETS}/{n}.png',cv2.IMREAD_UNCHANGED); return im
PROP={'bell':rgba('prop0'),'rope':rgba('prop1'),'post':rgba('prop2'),'lantern':rgba('prop3')}
CAST={n:Puppet2(n) for n in ['woman','priest','doctor','man']}
CAST['man2']=Puppet2('man',shift=40); CAST['woman2']=Puppet2('woman',shift=90); CAST['doctor2']=Puppet2('doctor',shift=25); CAST['priest2']=Puppet2('priest',shift=60)
ease=lambda p:3*p*p-2*p**3
clamp=lambda x,a=0,b=1:max(a,min(b,x))
_surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); _ctx=cairo.Context(_surf)
def cairo_over(fr,fn):
    _ctx.save(); _ctx.set_operator(cairo.OPERATOR_CLEAR); _ctx.paint(); _ctx.restore(); fn(_ctx); _surf.flush()
    a=np.frombuffer(_surf.get_data(),np.uint8).reshape(H,W,4).astype(np.float32)/255.; return a[...,:3]+fr*(1-a[...,3:4])
def pulse(T): 
    v=0
    for h in hits:
        if h<=T<h+1.0: v=max(v,math.exp(-(T-h)*10))
    return v
def bell_angle(T):
    a=0
    for h in hits:
        dt=T-h
        if 0<=dt<5: a+=14*math.exp(-dt*0.9)*math.sin(2*math.pi*dt/1.1)
    return a
def put_rgba(fr,piece,pivot,pos,angle=0,scale=1.0,blur=0,shear=0):
    c=put2(np.zeros((H,W,4),np.float32),piece,pivot,pos,angle,scale,shear)
    if blur>0: c=cv2.GaussianBlur(c,(0,0),blur)
    return c[...,:3]+fr*(1-c[...,3:4])
def draw_char(fr,name,T,x,feet,Hs,mood='stand',phase=0.0,head='calm',flip=False,blur=0,sil=None,lookup=0.0,shadow=True):
    p=CAST[name]; ch=p.render(T,mood,phase,head,lookup=lookup); S=Hs/1000.; fc=430+p.feet_off; sx=-S if flip else S
    M=np.float32([[sx,0,x-500*sx],[0,S,feet-fc*S]])
    chw=cv2.warpAffine(ch,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    if blur>0: chw=cv2.GaussianBlur(chw,(0,0),blur)
    if sil is not None: chw[...,:3]=np.array(sil,np.float32)*chw[...,3:4]
    elif shadow:
        sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(int(x),int(feet+6)),(int(0.17*Hs),max(2,int(0.025*Hs))),0,0,360,0.30,-1); sh=cv2.GaussianBlur(sh,(0,0),8); fr=fr*(1-sh[...,None])
    hands={}
    for side,((hx,hy),fa) in p.hands.items():
        sxp=M[0,0]*hx+M[0,2]; syp=M[1,1]*hy+M[1,2]; hands[side]=((sxp,syp),(180-fa) if flip else fa,S)
    return chw[...,:3]+fr*(1-chw[...,3:4]),hands
def axe_overlay(c,hand,col=(0.30,0.27,0.25),metal=(0.75,0.78,0.80),L=330):
    (hx,hy),fa,S=hand; r=math.radians(fa); dx,dy=math.cos(r),math.sin(r); nx,ny=-dy,dx; k=S*1.0
    p0=(hx-dx*0.45*L*k,hy-dy*0.45*L*k); p1=(hx+dx*0.75*L*k,hy+dy*0.75*L*k)
    c.set_line_width(16*k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.move_to(*p0); c.line_to(*p1); c.stroke()
    bx,by=p1; c.set_source_rgb(*metal); c.move_to(bx-dx*10*k,by-dy*10*k); c.line_to(bx+nx*105*k+dx*20*k,by+ny*105*k+dy*20*k); c.line_to(bx+nx*105*k-dx*70*k,by+ny*105*k-dy*70*k); c.line_to(bx-dx*70*k,by-dy*70*k); c.close_path(); c.fill_preserve(); c.set_source_rgb(0.15,0.1,0.08); c.set_line_width(5*k); c.stroke()
def moon(fr,x=860,y=330,r=78):
    def f(c):
        g=cairo.RadialGradient(x,y,r*0.6,x,y,r*3); g.add_color_stop_rgba(0,1,0.95,0.7,0.45); g.add_color_stop_rgba(1,1,0.95,0.7,0); c.set_source(g); c.arc(x,y,r*3,0,6.3); c.fill()
        c.set_source_rgb(1,0.96,0.80); c.arc(x,y,r,0,6.3); c.fill()
    return cairo_over(fr,f)
def banner_fn(lines,age,y=760,size=122,col=(1,1,1)):
    def f(c):
        if age<0: return
        pop=clamp(age/0.2); scale=0.55+0.45*pop+0.14*math.sin(pop*math.pi); alpha=clamp(age/0.1)
        c.save(); c.translate(W/2,y); c.scale(scale,scale)
        c.select_font_face("Poppins",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
        for i,line in enumerate(lines):
            sz=size; c.set_font_size(sz); e=c.text_extents(line)
            if e[2]>940: sz=size*940/e[2]; c.set_font_size(sz); e=c.text_extents(line)
            c.move_to(-e[2]/2-e[0],i*size*1.12); c.text_path(line)
            c.set_source_rgba(0.1,0.06,0.04,alpha); c.set_line_width(sz*0.2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
            c.set_source_rgba(col[0],col[1],col[2],alpha); c.fill()
        c.restore()
    return f
def daycard_fn(txt,age):
    def f(c):
        if age<0: return
        pop=clamp(age/0.25); sc=0.5+0.5*pop+0.18*math.sin(pop*math.pi)
        c.save(); c.translate(250,400); c.rotate(-0.07); c.scale(sc,sc)
        c.set_source_rgba(0,0,0,0.35); c.rectangle(-170+8,-60+10,340,120); c.fill()
        c.set_source_rgb(0.90,0.78,0.55); c.rectangle(-170,-60,340,120); c.fill(); c.set_source_rgb(0.42,0.26,0.12); c.set_line_width(7); c.rectangle(-170,-60,340,120); c.stroke(); c.rectangle(-156,-46,312,92); c.set_line_width(2.5); c.stroke()
        c.select_font_face("Poppins",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(78); e=c.text_extents(txt); c.move_to(-e[2]/2-e[0],28); c.set_source_rgb(0.32,0.17,0.08); c.show_text(txt); c.restore()
    return f
OPEN=[("IN 1409, IN THE",[('IN',0),('1409,',1),('IN',0),('THE',0)]),("VILLAGE OF ASHVALE,",[('VILLAGE',0),('OF',0),('ASHVALE,',0)]),("THE BELL RANG",[('THE',0),('BELL',0),('RANG',0)]),("AT MIDNIGHT",[('AT',0),('MIDNIGHT',2)])]
def open_caption_fn(T):
    allw=[w for _,ws in OPEN for w in ws]; tot=sum(len(w[0])+1 for w in allw); s0,e0=starts[0],ends[0]
    def f(c):
        if T>e0+0.6: return
        al=1.0-clamp((T-(e0+0.2))/0.4); acc=0; c.select_font_face("Poppins",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(86)
        for li,(txt,ws) in enumerate(OPEN):
            wd=[c.text_extents(w[0]+" ")[4] for w in ws]; x=W/2-(sum(wd)-c.text_extents(" ")[4])/2; y=330+li*108
            for (w,cl),wdt in zip(ws,wd):
                t_w=s0+(e0-s0)*acc/tot; acc+=len(w)+1
                if T>=t_w:
                    pop=clamp((T-t_w)/0.12); c.save(); c.translate(x+wdt/2,y-30); c.scale(0.85+0.15*pop,0.85+0.15*pop); c.translate(-(x+wdt/2),-(y-30))
                    c.move_to(x,y); c.text_path(w); c.set_source_rgba(0.1,0.06,0.04,al); c.set_line_width(18); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
                    col=[(1,1,1),(1,0.82,0.1),(0.9,0.3,0.2)][cl]; c.set_source_rgba(col[0],col[1],col[2],al); c.fill(); c.restore()
                x+=wdt
    return f
def water(fr,level,T,alpha=0.62):
    def f(c):
        c.move_to(0,H); c.line_to(0,level)
        for x in range(0,W+30,30): c.line_to(x,level+14*math.sin(x*0.02+T*3)+8*math.sin(x*0.05-T*2))
        c.line_to(W,H); c.close_path(); g=cairo.LinearGradient(0,level,0,H); g.add_color_stop_rgba(0,0.45,0.6,0.7,alpha); g.add_color_stop_rgba(1,0.2,0.3,0.4,alpha+0.2); c.set_source(g); c.fill_preserve()
        c.set_source_rgba(1,1,1,0.5); c.set_line_width(5); c.new_path(); c.move_to(0,level)
        for x in range(0,W+30,30): c.line_to(x,level+14*math.sin(x*0.02+T*3)+8*math.sin(x*0.05-T*2))
        c.stroke()
    return cairo_over(fr,f)
def sweat_fn(x,T,y0=700,col=(0.55,0.8,0.95),y1=None,dx2=-210):
    def one(c,x,ya,yb,ph,sz):
        u=((T*0.7+ph)%1.0); g=clamp(u/0.25); sl=clamp((u-0.25)/0.75); y=ya+(yb-ya)*sl*sl; a=1-clamp((u-0.85)/0.15); r=sz*(0.4+0.6*g)
        c.set_source_rgba(col[0],col[1],col[2],0.92*a); c.move_to(x,y-r*1.5); c.curve_to(x+r*1.0,y-r*0.1,x+r*1.1,y+r*1.0,x,y+r*1.1); c.curve_to(x-r*1.1,y+r*1.0,x-r*1.0,y-r*0.1,x,y-r*1.5); c.fill()
        c.set_source_rgba(1,1,1,0.75*a); c.arc(x-r*0.35,y+r*0.2,r*0.22,0,6.3); c.fill()
    def f(c):
        yb=y1 if y1 else y0+240
        one(c,x,y0,yb,0.0,34); one(c,x+dx2,y0+90,yb+60,0.5,24)
    return f
def card_fn(x,y,w,h,label,sub,col):
    def f(c):
        c.set_source_rgba(0.15,0.09,0.06,0.85); c.rectangle(x,y,w,h); c.fill(); c.set_source_rgb(*col); c.set_line_width(10); c.rectangle(x,y,w,h); c.stroke()
        c.select_font_face("Poppins",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
        for txt,sz,yy,cc in ((label,120,y+h*0.58,col),(sub,44,y+h*0.84,(1,1,1))):
            c.set_font_size(sz); e=c.text_extents(txt)
            if e[2]>w-40: sz=sz*(w-40)/e[2]; c.set_font_size(sz); e=c.text_extents(txt)
            c.move_to(x+w/2-e[2]/2-e[0],yy); c.set_source_rgb(*cc); c.show_text(txt)
    return f
OV=[]
def ovl(fr,fn):
    OV.append(fn); return fr
def blurbg(img,s): return cv2.GaussianBlur(img,(0,0),s)
def fg_props(fr,camx,T,items):
    for kind,wx,fac,hgt,blur in items:
        piece=PROP[kind]; sc=hgt/piece.shape[0]
        sx=wx-camx*fac
        if sx<-300 or sx>W+300: continue
        if kind=='lantern':
            fr=put_rgba(fr,piece,(piece.shape[1]/2,10),(sx,-20),4*math.sin(T*1.8+wx),sc,blur)
        else: fr=put_rgba(fr,piece,(piece.shape[1]/2,piece.shape[0]),(sx,H+40),0,sc,blur)
    return fr
CAM=lambda z=1.0,cx=540,cy=960,rot=0.0:dict(z=z,cx=cx,cy=cy,rot=rot)
# ---------------- shots ----------------
def S_night_wide(T,t,p,d):
    camx=ease(p)*2000; fr=street('night',camx); fr=moon(fr)
    fr=fg_props(fr,camx,T,[('lantern',900,1.7,640,0),('post',2500,1.7,1500,5),('lantern',3600,1.7,640,0)])
    fr=ovl(fr,open_caption_fn(T)); return fr,CAM(1+0.05*p)
def S_belfry_bell(T,t,p,d):
    fr=plate('belfry','night'); ang=bell_angle(T)
    fr=put_rgba(fr,PROP['rope'],(38,0),(540,900),ang*0.35,0.9)
    fr=put_rgba(fr,PROP['bell'],(PROP['bell'].shape[1]/2,40),(540,300),ang,1.36)
    fr=ovl(fr,open_caption_fn(T)); fr=np.clip(fr+pulse(T)*0.10,0,1); return fr,CAM(1+0.08*p,540,700)
def S_belfry_rope(T,t,p,d):
    fr=plate('belfry','night'); ang=bell_angle(T)
    fr=put_rgba(fr,PROP['rope'],(38,0),(540,900),ang*0.35+3*math.sin(T*3),0.9)
    fr=put_rgba(fr,PROP['bell'],(PROP['bell'].shape[1]/2,40),(540,300),ang,1.36)
    return fr,CAM(1.6+0.5*ease(p),540,1450,-2*(1-p))
def S_man_look(T,t,p,d):
    fr=blurbg(street('night',1500),5); fr,_=draw_char(fr,'man',T,540,2000,1700,'stand',0,'calm',lookup=-14); fr=moon(fr,300,280,70); return fr,CAM(1.0+0.07*p,540,700,-3+2*p)
def S_dawn_walk(T,t,p,d):
    camx=300+(T-shots_t0['dawn_walk'])*260; fr=street('dawn',camx); tl=T-shots_t0['dawn_walk']
    for k,(n,wx,fy,hs,bl) in enumerate([('man',700,1470,620,2.5),('woman2',1100,1480,640,2.5),('doctor',950,1590,780,0),('woman',1250,1600,780,0),('man2',1000,1710,950,0),('priest',1500,1720,950,0)]):
        x=wx+tl*105-camx; fr,_=draw_char(fr,n,T,x,fy,hs,'march',k*1.1,'calm',blur=bl)
    fr=fg_props(fr,camx,T,[('post',1300,1.7,1600,6),('post',2300,1.7,1600,6)]); return fr,CAM(1.03+0.04*p)
def S_face_tired(T,t,p,d):
    fr=blurbg(street('dawn',1500),16); pp=CAST['woman']; S=3.6; ch=pp.render(T,'tired',0,'calm'); hc=pp.head_center(0)
    M=np.float32([[S,0,W/2-hc[0]*S+math.sin(T*22)*3],[0,S,880-hc[1]*S]]); chw=cv2.warpAffine(ch,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0)); fr=chw[...,:3]+fr*(1-chw[...,3:4])
    return cairo_over(fr,sweat_fn(610,T,640,y1=900,dx2=-230)),CAM(1+0.1*p,540,880,1-2*p)
def S_day2_street(T,t,p,d):
    camx=1700+60*p; fr=street('day',camx); tl=T-shots_t0['day2_street']
    pj=pulse(T)
    for k,(n,x,fy,hs,bl) in enumerate([('man',150,1480,640,2.5),('priest',930,1480,640,2.5),('doctor',380,1590,800,0),('woman',720,1590,800,0),('man2',250,1700,960,0),('woman2',860,1700,960,0)]):
        fr,_=draw_char(fr,n,T,x,fy,hs,'ears',k*0.9,'alt' if pj>0.3 else 'calm',blur=bl)
    fr=ovl(fr,daycard_fn("DAY 2",tl-0.1)); fr=np.clip(fr+pj*0.12,0,1)
    return fr,CAM(1.02+0.05*p+0.02*pj,540,960,0.8*math.sin(T*40)*pj)
def S_bell_close(T,t,p,d):
    fr=blurbg(plate('belfry','dawn'),9); ang=bell_angle(T)*1.4; k=2.3; piece=PROP['bell']
    fr=put_rgba(fr,piece,(piece.shape[1]/2,40),(540,-40),ang,k); fr=np.clip(fr+pulse(T)*0.14,0,1)
    return fr,CAM(1.05+0.1*p,540,900,0.8*math.sin(T*50)*pulse(T))
def S_crowd_dusk(T,t,p,d):
    camx=1500+120*p; fr=street('dusk',camx)
    rows=[[('man',120,1450,600,2.5),('woman2',350,1450,600,2.5),('priest',760,1450,600,2.5),('doctor2',960,1450,600,2.5)],[('doctor',230,1560,760,0),('woman',540,1570,780,0),('man2',850,1560,760,0)],[('priest2',140,1700,950,0),('man',930,1700,950,0)]]
    k=0
    for row in rows:
        for n,x,fy,hs,bl in row: fr,_=draw_char(fr,n,T,x,fy,hs,'tired',k*1.3,'calm',blur=bl); k+=1
    return fr,CAM(1.0+0.09*p,540,1000)
def S_face_tear(T,t,p,d):
    fr=blurbg(street('dusk',1900),16); pp=CAST['woman2']; S=3.8; ch=pp.render(T,'tired',1.0,'calm'); hc=pp.head_center(0)
    M=np.float32([[S,0,W/2-hc[0]*S],[0,S,900-hc[1]*S]]); chw=cv2.warpAffine(ch,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0)); fr=chw[...,:3]+fr*(1-chw[...,3:4])
    def tear(c):
        y=760+clamp((T-shots_t0['face_tear'])/1.5)*300; c.set_source_rgba(0.7,0.88,1,0.9); c.move_to(700,y-30); c.curve_to(725,y,728,y+26,700,y+36); c.curve_to(672,y+26,675,y,700,y-30); c.fill()
    return cairo_over(fr,tear),CAM(1.05+0.12*p,700,820)
LABELS=[("AURICLE",97,78),("SKULL",190,125),("OSSICLES",252,155),("COCHLEA",372,170),("EARDRUM",228,392),("EUSTACHIAN TUBE",300,422)]
def S_plate(T,t,p,d):
    fr=plate('plate','day')
    def f(c):
        c.select_font_face("Poppins",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(36)
        for i,(txt,x,y) in enumerate(LABELS):
            a=clamp((t-0.35-i*0.18)/0.25)
            if a<=0: continue
            e=c.text_extents(txt); X=x*2.5; Y=y*2.5
            tx=min(max(X-e[2]/2,40),W-40-e[2]); ty=Y-18 if y<300 else Y+48
            c.set_source_rgba(0.5,0.18,0.08,a); c.move_to(tx,ty); c.show_text(txt)
        a=clamp((t-0.2)/0.3); c.set_font_size(54); c.set_source_rgba(0.42,0.2,0.08,a); e=c.text_extents("PLATE I: THE RINGING EAR"); c.move_to(W/2-e[2]/2,1530); c.show_text("PLATE I: THE RINGING EAR")
        c.set_font_size(34); c.set_source_rgba(0.5,0.3,0.15,a); c.move_to(W/2-c.text_extents("Subject: the whole village of Ashvale")[2]/2,1590); c.show_text("Subject: the whole village of Ashvale")
        c.set_source_rgba(0.75,0.15,0.1,1); c.set_line_width(5); c.move_to(720,130)
        pts=[(720,130),(760,130),(775,100),(795,160),(815,120),(830,130),(1030,130)]
        n=int(len(pts)*clamp(t/1.2)); 
        for q in pts[:max(n,1)]: c.line_to(*q)
        c.stroke()
    fr=cairo_over(fr,f); return fr,CAM(1.0+0.07*p,540,800+200*p,0.8*math.sin(T*2))
def S_priest_night(T,t,p,d):
    camx=2100; fr=street('night',camx)
    for k,(n,x,fy,hs,bl) in enumerate([('man',120,1500,620,3),('woman',360,1500,620,3),('woman2',760,1500,620,3),('doctor',980,1500,620,3),('doctor2',230,1620,780,1.5),('man2',860,1620,780,1.5)]):
        fr,_=draw_char(fr,n,T,x,fy,hs,'ears',k*1.1,'calm',blur=bl)
    fr,_=draw_char(fr,'priest',T,540,1930,1350,'preach',0,'alt'); fr=moon(fr,880,300,70)
    fr=fg_props(fr,camx,T,[('lantern',2250,1.0,700,6)]); fr=ovl(fr,banner_fn(["A CURSE?"],t-0.5,y=520,size=190,col=(1,0.85,0.2)))
    return fr,CAM(1.0+0.08*p,540,1100,2-4*p)
def chamber_base(T,elders,heads,mood,grade='day'):
    base=plate('chamber',grade); fr=base.copy()
    for n,x,hs,hd,ph in elders: fr,_=draw_char(fr,n,T,x,1930,hs,mood,ph,hd,shadow=False)
    mask=np.zeros((H,W,1),np.float32); mask[1385:]=1; mask[1375:1385]=np.linspace(0,1,10)[:,None,None]
    fr=base*mask+fr*(1-mask); return fr
def S_chamber(T,t,p,d):
    fr=chamber_base(T,[('doctor',230,900,'calm',0),('priest',540,940,'calm',1),('man2',850,900,'calm',2)],None,'stand')
    fr=np.clip(fr*(1+0.05*math.sin(T*11)+0.03*math.sin(T*17)),0,1)
    fr=ovl(fr,banner_fn(["THE COUNCIL","MET IN SECRET"],t-0.3,y=520,size=125)); return fr,CAM(1.0+0.1*ease(p),540,1100)
def S_chamber_gasp(T,t,p,d):
    fr=chamber_base(T,[('doctor',210,900,'alt',0),('priest',540,940,'alt',1),('man2',870,900,'alt',2)],None,'gasp')
    fr=np.clip(fr*(1+0.05*math.sin(T*11)),0,1); fr=ovl(fr,banner_fn(["EVERY RING","WAS A WARNING"],t-0.9,y=520,size=125,col=(1,0.85,0.2)))
    return fr,CAM(1.25+0.15*ease(p),540,1250,-2+3*p)
def S_flood_rise(T,t,p,d):
    fr=street('dusk',1100)
    for k,(n,x,fy,hs) in enumerate([('man',200,1560,800),('woman',520,1600,860),('doctor',830,1560,800),('priest2',650,1700,920)]):
        fr,_=draw_char(fr,n,T,x,fy,hs,'gasp',k*1.4,'alt')
    fr=water(fr,1900-700*ease(p),T); return fr,CAM(1.0+0.06*p,540,1100,1.2*math.sin(T*2))
def S_crowd_mania(T,t,p,d):
    camx=1500; fr=street('dusk',camx)
    order=[('man',130,1450,600,'alt',2.5),('priest',950,1450,600,'alt',2.5),('doctor',340,1480,700,'alt',1.5),('woman2',740,1480,700,'alt',1.5),('man2',230,1600,820,'alt',0),('woman',830,1600,820,'alt',0),('doctor2',540,1720,980,'alt',0)]
    for k,(n,x,fy,hs,hd,bl) in enumerate(order): fr,_=draw_char(fr,n,T,x,fy,hs,'dance',k*1.9,hd,blur=bl)
    fr=ovl(fr,banner_fn(["THE VILLAGE","PANICKED"],t-0.3,y=520,size=135)); return fr,CAM(1.05+0.05*p,540,960,7*math.sin(T*1.7)+math.sin(T*30)*0.6)
SIL=(0.30,0.12,0.20)
def S_march(T,t,p,d):
    fr=plate('hills','day'); tl=T-shots_t0['march']; hand_list=[]
    for k in range(7):
        x=((k*190+tl*120+100)%1500)-200; fr,h=draw_char(fr,'man',T,x,1560,470,'march',k*0.9,'calm',sil=(0.42,0.20,0.30)); hand_list.append(h)
    for k in range(9):
        x=((k*165+tl*150)%1600)-250; fr,h=draw_char(fr,'man',T,x,1790,660,'march',k*0.7+3,'calm',sil=SIL); hand_list.append(h)
    def f(c):
        for h in hand_list: 
            if 'R' in h: axe_overlay(c,h['R'],col=(0.2,0.08,0.14),metal=(0.25,0.1,0.17))
    fr=cairo_over(fr,f); fr=ovl(fr,banner_fn(["THEY MARCHED","ON THE TOWER"],t-0.3,y=420,size=125,col=(1,0.9,0.7)))
    return fr,CAM(1.0+0.06*p)
def S_belfry_man(T,t,p,d):
    fr=plate('belfry','dawn'); ang=bell_angle(T); piece=PROP['bell']
    fr=put_rgba(fr,PROP['rope'],(38,0),(700,900),ang*0.35,0.9); fr=put_rgba(fr,piece,(piece.shape[1]/2,40),(700,300),ang,1.36)
    fr,h=draw_char(fr,'man',T,330,1890,1050,'axe',0,'calm')
    fr=cairo_over(fr,lambda c:axe_overlay(c,h['R'])); fr=np.clip(fr+pulse(T)*0.1,0,1); return fr,CAM(1.0+0.22*ease(p),420,1250,3-4*p)
def S_man_axe(T,t,p,d):
    fr=blurbg(plate('belfry','dawn'),14); pp=CAST['man']; S=3.4; ch=pp.render(T,'axe',0,'calm'); hc=pp.head_center(0)
    M=np.float32([[S,0,W/2-hc[0]*S],[0,S,820-hc[1]*S]]); chw=cv2.warpAffine(ch,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0)); fr=chw[...,:3]+fr*(1-chw[...,3:4])
    return cairo_over(fr,sweat_fn(690,T,600,y1=880,dx2=-330)),CAM(1.0+0.1*p,540,820,2*math.sin(T*3))
def S_flood_empty(T,t,p,d):
    fr=street('night',1300); fr=moon(fr,300,300,80); fr=water(fr,1750-560*ease(p),T,0.7)
    fr=fg_props(fr,1300,T,[('lantern',1450,1.0,700,0)]); return fr,CAM(1.0+0.08*p,540,1000)
def S_choice(T,t,p,d):
    fr=plate('belfry','night')*0.7; fr=fr.astype(np.float32); ang=bell_angle(T)
    fr=put_rgba(fr,PROP['rope'],(38,0),(540,500),ang*0.35,0.55); fr=put_rgba(fr,PROP['bell'],(PROP['bell'].shape[1]/2,40),(540,90),ang,0.95)
    fr,h=draw_char(fr,'man',T,540,1900,760,'axe',0,'calm'); fr=cairo_over(fr,lambda c:axe_overlay(c,h['R']))
    fr=ovl(fr,card_fn(70,830,440,300,"CUT","silence the bell",(0.95,0.5,0.4))); fr=ovl(fr,card_fn(570,830,440,300,"KEEP","let it ring",(0.5,0.85,0.95)))
    fr=ovl(fr,banner_fn(["CUT OR KEEP?"],t-0.2,y=730,size=135,col=(1,0.85,0.2))); fr=np.clip(fr+pulse(T)*0.08,0,1)
    return fr,CAM(1.0+0.01*math.sin(T*3))
SHOT_FN={'night_wide':S_night_wide,'belfry_bell':S_belfry_bell,'belfry_rope':S_belfry_rope,'man_look':S_man_look,'dawn_walk':S_dawn_walk,'face_tired':S_face_tired,'day2_street':S_day2_street,'bell_close':S_bell_close,'crowd_dusk':S_crowd_dusk,'face_tear':S_face_tear,'plate':S_plate,'priest_night':S_priest_night,'chamber':S_chamber,'chamber_gasp':S_chamber_gasp,'flood_rise':S_flood_rise,'crowd_mania':S_crowd_mania,'march':S_march,'belfry_man':S_belfry_man,'man_axe':S_man_axe,'flood_empty':S_flood_empty,'choice':S_choice}
shots_t0={s[0]:s[1] for s in shots}
GEN=set()
NIGHT={'night_wide','belfry_bell','belfry_rope','man_look','priest_night','flood_empty','choice'}
yy,xx=np.mgrid[0:H,0:W]; VIG=(1-0.5*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2).astype(np.float32)[...,None]
rng=np.random.default_rng(3); GR4=[(rng.standard_normal((H,W)).astype(np.float32)*0.03)[...,None] for _ in range(4)]
def render_frame(f):
    T=f/FPS
    for sh in shots:
        name,a,b,li=sh[:4]; P=sh[4] if len(sh)>4 else {}
        if a<=T<b: break
    t=T-a; d=b-a; p=clamp(t/d)
    OV.clear(); fr,cam=(SHOT_FN[name](T,t,p,d,P) if name in GEN else SHOT_FN[name](T,t,p,d))
    if P.get('banner'): fr=ovl(fr,banner_fn(P['banner'],t-0.3,y=P.get('banner_y',520),size=P.get('banner_size',125),col=tuple(P.get('banner_col',[1,1,1]))))
    z=cam['z']*(1+0.006*math.exp(-((T%BEAT)/BEAT)*5))
    if t<0.12: z*=1+0.05*(1-t/0.12)
    hx=3*math.sin(T*1.7)+2*math.sin(T*3.1+1); hy=2.5*math.sin(T*1.3+2)+2*math.sin(T*2.9); hr=0.25*math.sin(T*1.1)
    rot=math.radians(cam['rot']+hr); R=np.array([[math.cos(rot),-math.sin(rot)],[math.sin(rot),math.cos(rot)]],np.float32)*z
    c=np.array([cam['cx'],cam['cy']],np.float32); off=np.array([W/2+hx,H/2+hy],np.float32)-R@c
    M=np.hstack([R,off[:,None]]).astype(np.float32)
    fr=cv2.warpAffine(np.ascontiguousarray(fr.astype(np.float32)),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for fn in OV: fr=cairo_over(fr,fn)
    if name in NIGHT or P.get('grade')=='night': fr=fr*(1+0.04*math.sin(T*13)+0.025*math.sin(T*23+1))
    fr=np.clip(fr*VIG*(1+GR4[(f//3)%4]),0,1)
    fade=clamp(T/0.35)*clamp((total-T)/1.0); fr=fr*fade
    return (fr*255).astype(np.uint8)
