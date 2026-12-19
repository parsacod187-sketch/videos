"""Verwendung: python engine/gen.py stories/<name>.json  ->  out/<name>.mp4"""
import os, sys, json, subprocess, shutil, math
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROWS={0:(1455,600,2.5),1:(1580,780,0),2:(1715,950,0)}

def define_shots(lib):
    from lib import (street,plate,draw_char,put_rgba,PROP,CAST,CAM,ease,clamp,cairo_over,ovl,moon,water,sweat_fn,card_fn,banner_fn,
                     daycard_fn,fg_props,blurbg,bell_angle,pulse,np,cv2,math,W,H,axe_overlay,SHOT_FN,GEN,cairo)
    def people(fr,P,T,mood=None,camx=None):
        for k,(n,x,row) in enumerate(P.get('people',[])):
            fy,hs,bl=ROWS[row]; fr,_=draw_char(fr,n,T,x,fy,hs,P.get('mood',mood or 'stand'),k*1.3,P.get('head','calm'),blur=bl)
        return fr
    def g_street(T,t,p,d,P):
        x0,x1=P.get('pan',[1500,1700]); camx=x0+(x1-x0)*ease(p); fr=street(P.get('grade','day'),camx)
        if P.get('moon'): fr=moon(fr)
        fr=people(fr,P,T)
        for pr in P.get('props',[]): fr=fg_props(fr,camx,T,[tuple(pr)])
        if P.get('daycard'): fr=ovl(fr,daycard_fn(P['daycard'],t-0.1))
        z0,z1=P.get('zoom',[1.0,1.08]); return fr,CAM(z0+(z1-z0)*p,540,P.get('cy',980))
    def g_walk(T,t,p,d,P):
        grade=P.get('grade','dawn'); camx=300+t*260; fr=street(grade,camx); sp=P.get('speed',105)
        for k,(n,x,row) in enumerate(P.get('people',[])):
            fy,hs,bl=ROWS[row]; fr,_=draw_char(fr,n,T,x+t*sp-0*camx,fy,hs,'march',k*1.1,'calm',blur=bl)
        fr=fg_props(fr,camx,T,[('post',1300,1.7,1600,6)]); return fr,CAM(1.03+0.04*p)
    def g_face(T,t,p,d,P):
        pp=CAST[P['char']]; S=P.get('scale',3.5); ch=pp.render(T,P.get('mood','tired'),P.get('phase',0),P.get('head','calm')); hc=pp.head_center(0)
        if P.get('bg','street')=='belfry': fr=blurbg(plate('belfry',P.get('grade','dawn')),14)
        else: fr=blurbg(street(P.get('grade','dawn'),P.get('bgx',1500)),16)
        M=np.float32([[S,0,W/2-hc[0]*S+math.sin(T*22)*(2 if P.get('mood')=='tired' else 0)],[0,S,880-hc[1]*S]])
        cw=cv2.warpAffine(ch,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0)); fr=cw[...,:3]+fr*(1-cw[...,3:4])
        fx=P.get('fx')
        if fx=='sweat': fr=ovl(fr,sweat_fn(610,T,640,y1=900,dx2=-230))
        if fx=='tear':
            def tear(c):
                y=760+clamp(t/1.5)*300; c.set_source_rgba(0.7,0.88,1,0.9); c.move_to(700,y-30); c.curve_to(725,y,728,y+26,700,y+36); c.curve_to(672,y+26,675,y,700,y-30); c.fill()
            fr=ovl(fr,tear)
        return fr,CAM(1+0.1*p,540,880,1-2*p)
    def g_crowd(T,t,p,d,P):
        fr=street(P.get('grade','dusk'),P.get('bgx',1500)); fr=people(fr,P,T)
        if P.get('daycard'): fr=ovl(fr,daycard_fn(P['daycard'],t-0.1))
        return fr,CAM(1.0+0.09*p,540,1000,P.get('shake',0)*math.sin(T*30))
    def g_council(T,t,p,d,P):
        base=plate('chamber',P.get('grade','day')); fr=base.copy()
        for n,x,hs,hd,ph in P.get('elders',[['doctor',230,900,'calm',0],['priest',540,940,'calm',1],['man',850,900,'calm',2]]):
            fr,_=draw_char(fr,n,T,x,1930,hs,P.get('mood','stand'),ph,hd,shadow=False)
        mask=np.zeros((H,W,1),np.float32); mask[1385:]=1; mask[1375:1385]=np.linspace(0,1,10)[:,None,None]; fr=base*mask+fr*(1-mask)
        fr=np.clip(fr*(1+0.05*math.sin(T*11)+0.03*math.sin(T*17)),0,1)
        z0,z1=P.get('zoom',[1.0,1.12]); return fr,CAM(z0+(z1-z0)*ease(p),540,1150)
    def g_march(T,t,p,d,P):
        fr=plate('hills','day'); hl=[]
        for k in range(7):
            x=((k*190+t*120+100)%1500)-200; fr,h=draw_char(fr,'man',T,x,1560,470,'march',k*0.9,'calm',sil=(0.42,0.20,0.30)); hl.append(h)
        for k in range(9):
            x=((k*165+t*150)%1600)-250; fr,h=draw_char(fr,'man',T,x,1790,660,'march',k*0.7+3,'calm',sil=(0.30,0.12,0.20)); hl.append(h)
        if P.get('weapon','axe')=='axe':
            fr=cairo_over(fr,lambda c:[axe_overlay(c,h['R'],col=(0.2,0.08,0.14),metal=(0.25,0.1,0.17)) for h in hl if 'R' in h])
        return fr,CAM(1.0+0.06*p)
    def g_flood(T,t,p,d,P):
        fr=street(P.get('grade','dusk'),1100); fr=people(fr,P,T)
        a,b=P.get('water',[1900,1200]); fr=water(fr,a+(b-a)*ease(p),T,P.get('alpha',0.62)); return fr,CAM(1.0+0.06*p,540,1100,1.2*math.sin(T*2))
    def g_belfry(T,t,p,d,P):
        fr=plate('belfry',P.get('grade','dawn')); ang=bell_angle(T) if P.get('swing',True) else 0; bx=P.get('bell_x',540)
        fr=put_rgba(fr,PROP['rope'],(38,0),(bx,900),ang*0.35,0.9); fr=put_rgba(fr,PROP['bell'],(PROP['bell'].shape[1]/2,40),(bx,300),ang,1.36)
        if P.get('man'):
            fr,h=draw_char(fr,P['man'],T,330,1890,1050,'axe',0,'calm'); fr=ovl(fr,lambda c:axe_overlay(c,h['R']))
        fr=np.clip(fr+pulse(T)*0.1,0,1); z0,z1=P.get('zoom',[1.0,1.15]); return fr,CAM(z0+(z1-z0)*ease(p),540,P.get('cy',900),P.get('rot',0)*(1-p))
    def g_bellclose(T,t,p,d,P):
        fr=blurbg(plate('belfry',P.get('grade','dawn')),9); ang=bell_angle(T)*1.4; pc=PROP['bell']
        fr=put_rgba(fr,pc,(pc.shape[1]/2,40),(540,-40),ang,2.3); fr=np.clip(fr+pulse(T)*0.14,0,1); return fr,CAM(1.05+0.1*p,540,900)
    def g_choice(T,t,p,d,P):
        a=P['a']; b=P['b']; fr=(plate('belfry','night')*0.7).astype(np.float32) if P.get('bg','belfry')=='belfry' else street('night',1500)*0.7
        ang=bell_angle(T)*0.6; fr=put_rgba(fr,PROP['rope'],(38,0),(540,500),ang*0.35,0.55); fr=put_rgba(fr,PROP['bell'],(PROP['bell'].shape[1]/2,40),(540,90),ang,0.95)
        fr,_=draw_char(fr,P.get('char','man'),T,540,1900,760,'stand',0,'calm')
        fr=ovl(fr,card_fn(70,830,440,300,a[0],a[1],(0.95,0.5,0.4))); fr=ovl(fr,card_fn(570,830,440,300,b[0],b[1],(0.5,0.85,0.95)))
        fr=ovl(fr,banner_fn([P.get('question','WHAT WOULD YOU DO?')],t-0.2,y=730,size=P.get('qsize',120),col=(1,0.85,0.2)))
        return fr,CAM(1.0+0.01*math.sin(T*3))
    for name,fn in dict(street=g_street,walk=g_walk,face=g_face,crowd=g_crowd,council=g_council,march=g_march,flood=g_flood,belfry=g_belfry,bell_close=g_bellclose,choice=g_choice).items():
        SHOT_FN[name]=fn; GEN.add(name)

def main():
    story_path=os.path.abspath(sys.argv[1]); story=json.load(open(story_path)); name=os.path.splitext(os.path.basename(story_path))[0]
    out=os.path.abspath(os.environ.get('OUT','out')); work=os.path.join(out,name+'_work'); os.makedirs(work,exist_ok=True)
    for f,u in (('kokoro.onnx','https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx'),('voices.bin','https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin')):
        p=os.path.join(HERE,'models',f)
        if not os.path.exists(p) or os.path.getsize(p)<1e6:
            os.makedirs(os.path.dirname(p),exist_ok=True); subprocess.run(['curl','-sL','-o',p,u],check=True)
        os.environ['KOKORO' if f=='kokoro.onnx' else 'VOICES']=p
    import audio; total=audio.build(story,work)
    if os.environ.get('SKIP_RENDER'): print('audio only',total); return
    cmd=[sys.executable,__file__,'__render__',work]
    fps=30; nf=int(total*fps); half=nf//2
    ps=[subprocess.Popen(cmd+[str(a),str(b),os.path.join(work,f'p{i}.mp4')]) for i,(a,b) in enumerate([(0,half),(half,nf)])]
    for p in ps:
        if p.wait()!=0: sys.exit('Render fehlgeschlagen')
    open(os.path.join(work,'l.txt'),'w').write("file p0.mp4\nfile p1.mp4\n")
    final=os.path.join(out,name+'.mp4')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i',os.path.join(work,'l.txt'),'-i',os.path.join(work,'mix.wav'),'-map','0:v','-map','1:a',
                    '-c:v','libx264','-preset','medium','-crf','29','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',final],check=True)
    print('fertig',final)

def render_part(work,a,b,outp):
    os.environ['STORY_TL']=os.path.join(work,'timeline.json')
    import lib; define_shots(lib)
    ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',outp],stdin=subprocess.PIPE)
    for f in range(a,b): ff.stdin.write(lib.render_frame(f).tobytes())
    ff.stdin.close(); ff.wait()

if __name__=='__main__':
    if sys.argv[1]=='__render__': render_part(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
    elif sys.argv[1]=='__preview__':
        os.environ['STORY_TL']=os.path.join(sys.argv[2],'timeline.json'); import lib; define_shots(lib); import cv2,numpy as np
        tl=json.load(open(os.environ['STORY_TL'])); ims=[]
        for sh in tl['shots']:
            f=int((sh[1]+(sh[2]-sh[1])*0.55)*30); ims.append(cv2.resize(lib.render_frame(f),(216,384)))
        while len(ims)%7: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.path.join(sys.argv[2],'preview.png'),np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)])); print('preview ok')
    else: main()
