import cv2, numpy as np, math
import chars
from chars import Puppet, load_sheet, hue, CW, CH
def put2(canvas,piece,pivot,pos,angle,scale=1.0,shear=0.0,premult=None):
    r=math.radians(angle); c,s=math.cos(r),math.sin(r)
    R=np.array([[c,-s],[s,c]],np.float32)@np.array([[1,shear],[0,1]],np.float32)*scale
    off=np.array(pos,np.float32)-R@np.array(pivot,np.float32)
    M=np.hstack([R,off[:,None]]).astype(np.float32)
    pm=piece.astype(np.float32)/255. if premult is None else premult
    if premult is None: pm[...,:3]*=pm[...,3:4]
    wr=cv2.warpAffine(pm,M,(canvas.shape[1],canvas.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    return wr+canvas*(1-wr[...,3:4])
class Puppet2(Puppet):
    def render(self,t,mood='dance',phase=0.0,head='calm',freq=2.15,lookup=0.0):
        P=self.P; c=np.zeros((CH,CW,4),np.float32); w=2*math.pi*freq/2; ph=w*t+phase
        sh=0.03*math.sin(ph); by=0; tilt=0; ht=0; legs=(2,-2)
        if mood=='dance':
            by=-30*abs(math.sin(math.pi*freq*t+phase/2)); tilt=7*math.sin(ph); aL=105+80*math.sin(ph); aR=75-80*math.sin(ph+1.2)
            bL=55+45*math.sin(2*ph+1); bR=-55-45*math.sin(2*ph); legs=(26*math.sin(ph),-26*math.sin(ph)); ht=-10*math.sin(ph); sh=0.14*math.sin(ph+0.6)
        elif mood=='tired':
            by=-10*abs(math.sin(math.pi*freq*t*0.5+phase))+16; tilt=10*math.sin(ph*0.5); aL=108+28*math.sin(ph*0.5); aR=72-28*math.sin(ph*0.5+1)
            bL=18; bR=-18; legs=(10*math.sin(ph*0.5),-10*math.sin(ph*0.5)); ht=-14+6*math.sin(ph*0.5); sh=0.06*math.sin(ph*0.5)
        elif mood=='preach':
            by=-6*abs(math.sin(math.pi*freq*t/2)); tilt=2*math.sin(ph); aL=215+12*math.sin(ph*2); aR=-35-12*math.sin(ph*2); bL=-25; bR=25; legs=(3,-3)
        elif mood=='march':
            sp=math.pi*freq*0.9; by=-14*abs(math.sin(sp*t+phase)); tilt=2*math.sin(sp*t+phase); a=math.sin(sp*t+phase)
            legs=(28*a,-28*a); aL=95+26*a; aR=85-26*a; bL=15; bR=-15; ht=2*a; sh=0.05*a
        elif mood=='ears':
            by=-4*abs(math.sin(t*9+phase)); tilt=3*math.sin(t*7+phase); aL=215+4*math.sin(t*11); bL=85; aR=-35-4*math.sin(t*11); bR=-85; ht=3*math.sin(t*8+phase)
        elif mood=='gasp':
            by=-6*abs(math.sin(t*6+phase)); aL=150+6*math.sin(t*9+phase); bL=40; aR=30-6*math.sin(t*9+phase); bR=-40; ht=-4+3*math.sin(t*5+phase)
        elif mood=='axe':
            by=-5*abs(math.sin(t*5)); tilt=3*math.sin(t*4); aL=95; bL=10; aR=-65+6*math.sin(t*6); bR=-10; ht=-6
        else:
            by=2*math.sin(t*2+phase); tilt=0; aL=98; aR=82; bL=10; bR=-10; ht=2*math.sin(t*1.5+phase)
        ht+=lookup
        nx,ny=500,430+by; tp=(self.tw/2,0.03*self.th); org=(nx-tp[0],ny-tp[1])
        rot=chars.rot
        def tw_(loc): return rot((org[0]+loc[0],org[1]+loc[1]),(nx,ny),tilt)
        for key,hx,ang in (('legL',0.27,legs[0]),('legR',0.73,legs[1])):
            p=P[key]; c=put2(c,p,(p.shape[1]/2,0.06*p.shape[0]),tw_((hx*self.tw,0.92*self.th)),ang+tilt*0.4)
        c=put2(c,P['torso'],tp,(nx,ny),tilt,1.0,sh)
        hands={}
        for uk,fk,sx,ang,bend,side in (('uarmL','farmL',0.17,aL,bL,'L'),('uarmR','farmR',0.83,aR,bR,'R')):
            u=P[uk]; f=P[fk]; sp_=tw_((sx*self.tw,0.09*self.th)); piv=(u.shape[1]/2,0.13*u.shape[0])
            c=put2(c,u,piv,sp_,ang-90); L=0.76*u.shape[0]
            e=(sp_[0]+math.cos(math.radians(ang))*L,sp_[1]+math.sin(math.radians(ang))*L)
            c=put2(c,f,(f.shape[1]/2,0.08*f.shape[0]),e,ang-90+bend)
            fa=ang+bend; fl=0.9*f.shape[0]
            hands[side]=((e[0]+math.cos(math.radians(fa))*fl,e[1]+math.sin(math.radians(fa))*fl),fa)
        hd=P['head_alt' if head=='alt' else 'head_calm']
        c=put2(c,hd,(hd.shape[1]/2,0.93*hd.shape[0]),(nx,ny+0.05*self.th),ht+tilt)
        self.hands=hands
        return c
