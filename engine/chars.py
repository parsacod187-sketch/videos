import os
ASSETS=os.environ.get('ASSETS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets'))
import cv2, numpy as np, math
CW,CH=1100,1600
def load_sheet(name):
    im=cv2.imread(ASSETS+f'/{name}.png',cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    a=im[...,3]
    if a.min()>200:
        d=np.abs(im[...,:3].astype(int)-255).sum(2); im[...,3]=np.clip((d-20)*6,0,255).astype(np.uint8)
    m=cv2.dilate((im[...,3]>10).astype(np.uint8),np.ones((7,7),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    comps=[(st[i],cen[i],i) for i in range(1,n) if st[i][4]>700]
    comps.sort(key=lambda c:c[1][1])
    heads=sorted(comps[:2],key=lambda c:c[1][0]); legs=sorted(comps[-2:],key=lambda c:c[1][0])
    rest=comps[2:-2]; torso=max(rest,key=lambda c:c[0][4]); rest=[c for c in rest if c is not torso]
    left=sorted([c for c in rest if c[1][0]<torso[1][0]],key=lambda c:c[1][1]); right=sorted([c for c in rest if c[1][0]>=torso[1][0]],key=lambda c:c[1][1])
    def crop(c):
        x,y,w,h,_=c[0]; p=im[y:y+h,x:x+w].copy(); mk=(lab[y:y+h,x:x+w]==c[2]).astype(np.uint8); mk=cv2.dilate(mk,np.ones((5,5),np.uint8)); p[...,3]=p[...,3]*mk; return p
    return dict(head_calm=crop(heads[0]),head_alt=crop(heads[1]),torso=crop(torso),uarmL=crop(left[0]),farmL=crop(left[1]),uarmR=crop(right[0]),farmR=crop(right[1]),legL=crop(legs[0]),legR=crop(legs[1]))
def hue(img,shift):
    out=img.copy(); hsv=cv2.cvtColor(out[...,:3],cv2.COLOR_BGR2HSV); hsv[...,0]=(hsv[...,0].astype(int)+shift)%180; out[...,:3]=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR); return out
class Puppet:
    def __init__(self,name,shift=0):
        raw=load_sheet(name)
        hh=raw['head_calm'].shape[0]; th=raw['torso'].shape[0]; lh=raw['legL'].shape[0]
        self.k=1000.0/(0.85*hh+th+0.9*lh)
        self.P={}
        for key,p in raw.items():
            q=cv2.resize(p,(max(2,int(p.shape[1]*self.k)),max(2,int(p.shape[0]*self.k))),interpolation=cv2.INTER_AREA)
            if shift and key in('torso','uarmL','uarmR'): q=hue(q,shift)
            self.P[key]=q
        P=self.P; self.th=P['torso'].shape[0]; self.tw=P['torso'].shape[1]
        self.feet_off=0.92*self.th+0.94*P['legL'].shape[0]   # feet y relative to neck y
    def head_center(self,by=0):
        hh=self.P['head_calm'].shape[0]; return (500,430+by+0.05*self.th-0.45*hh)
    def render(self,t,mood='dance',phase=0.0,head='calm',freq=2.15):
        P=self.P; c=np.zeros((CH,CW,4),np.float32); w=2*math.pi*freq/2; ph=w*t+phase
        if mood=='dance':
            by=-30*abs(math.sin(math.pi*freq*t+phase/2)); tilt=7*math.sin(ph); aL=105+80*math.sin(ph); aR=75-80*math.sin(ph+1.2)
            bL=55+45*math.sin(2*ph+1); bR=-55-45*math.sin(2*ph); legs=(26*math.sin(ph),-26*math.sin(ph)); ht=-10*math.sin(ph)
        elif mood=='tired':
            by=-10*abs(math.sin(math.pi*freq*t*0.5+phase))+16; tilt=10*math.sin(ph*0.5); aL=108+28*math.sin(ph*0.5); aR=72-28*math.sin(ph*0.5+1)
            bL=18; bR=-18; legs=(10*math.sin(ph*0.5),-10*math.sin(ph*0.5)); ht=-14+6*math.sin(ph*0.5)
        elif mood=='preach':
            by=-6*abs(math.sin(math.pi*freq*t/2)); tilt=2*math.sin(ph); aL=215+12*math.sin(ph*2); aR=-35-12*math.sin(ph*2); bL=-25; bR=25; legs=(3,-3); ht=0
        else:
            by=2*math.sin(t*2+phase); tilt=0; aL=98; aR=82; bL=10; bR=-10; legs=(2,-2); ht=2*math.sin(t*1.5+phase)
        nx,ny=500,430+by; tp=(self.tw/2,0.03*self.th); org=(nx-tp[0],ny-tp[1])
        def tw_(loc): return rot((org[0]+loc[0],org[1]+loc[1]),(nx,ny),tilt)
        for key,hx,ang in (('legL',0.40,legs[0]),('legR',0.60,legs[1])):
            p=P[key]; c=put(c,p,(p.shape[1]/2,0.06*p.shape[0]),tw_((hx*self.tw,0.92*self.th)),ang+tilt*0.4)
        c=put(c,P['torso'],tp,(nx,ny),tilt)
        for uk,fk,sx,ang,bend in (('uarmL','farmL',0.17,aL,bL),('uarmR','farmR',0.83,aR,bR)):
            u=P[uk]; f=P[fk]; sh=tw_((sx*self.tw,0.09*self.th)); piv=(u.shape[1]/2,0.13*u.shape[0])
            c=put(c,u,piv,sh,ang-90); L=0.76*u.shape[0]
            e=(sh[0]+math.cos(math.radians(ang))*L,sh[1]+math.sin(math.radians(ang))*L)
            c=put(c,f,(f.shape[1]/2,0.08*f.shape[0]),e,ang-90+bend)
        hd=P['head_alt' if head=='alt' else 'head_calm']; c=put(c,hd,(hd.shape[1]/2,0.93*hd.shape[0]),(nx,ny+0.05*self.th),ht+tilt)
        return c
def over(dst,src): return src+dst*(1-src[...,3:4])
def put(canvas,piece,pivot,pos,angle,scale=1.0):
    M=cv2.getRotationMatrix2D((float(pivot[0]),float(pivot[1])),-angle,scale)
    M[0,2]+=pos[0]-pivot[0]; M[1,2]+=pos[1]-pivot[1]
    pm=piece.astype(np.float32)/255.; pm[...,:3]*=pm[...,3:4]
    wr=cv2.warpAffine(pm,M,(canvas.shape[1],canvas.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    return over(canvas,wr)
def rot(pt,c,deg):
    r=math.radians(deg); dx,dy=pt[0]-c[0],pt[1]-c[1]
    return (c[0]+dx*math.cos(r)-dy*math.sin(r),c[1]+dx*math.sin(r)+dy*math.cos(r))
