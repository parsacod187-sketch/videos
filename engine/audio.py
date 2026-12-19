"""Erzeugt Sprecher + Musik + Effekte und die Zeitleiste aus einer Story-JSON."""
import math, json, os, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
SR=24000; BPM=129; BEAT=60/BPM; HB=BEAT/2
HERE=os.path.dirname(os.path.abspath(__file__))
BELL_TYPES={'belfry','bell_close'}

def build(story, outdir):
    from kokoro_onnx import Kokoro
    beats=story['beats']; LINES=[b['line'] for b in beats]
    k=Kokoro(os.environ.get('KOKORO','kokoro.onnx'),os.environ.get('VOICES','voices.bin'))
    voice_id=story.get('voice','am_michael')
    auds=[k.create(t,voice=voice_id,speed=0.96,lang='en-us')[0] for t in LINES]
    snap=lambda x:math.ceil(x/HB)*HB
    t=snap(2.4); starts=[]; ends=[]; span=[]
    for a in auds:
        d=len(a)/SR; starts.append(t); ends.append(t+d); nxt=snap(t+d+0.45); span.append((t-0.15,nxt-0.15)); t=nxt
    total=snap(t+1.6); span[0]=(0.0,span[0][1])
    shots=[]
    for li,b in enumerate(beats):
        s0,s1=span[li]; sl=b['shots']; tot=sum(x.get('w',1) for x in sl); acc=0
        for sh in sl:
            a=s0+(s1-s0)*acc/tot; acc+=sh.get('w',1); e=s0+(s1-s0)*acc/tot
            a=round(a/HB)*HB if a>0 else 0; e=round(e/HB)*HB
            P=dict(sh); P['banner']=P.get('banner') or None
            shots.append([sh['type'],a,e,li,P])
    for i in range(len(shots)-1): shots[i][2]=shots[i+1][1]
    shots[-1][2]=total
    hits=[]
    for name,a,b,li,P in shots:
        if name in BELL_TYPES:
            x=a+0.2
            while x<b-0.3: hits.append(x); x+=0.9
    hits=sorted(set(round(h,3) for h in hits))
    energy=[b.get('energy',1) for b in beats]
    json.dump(dict(starts=starts,ends=ends,lines=LINES,shots=shots,hits=hits,total=total,beat=BEAT),open(os.path.join(outdir,'timeline.json'),'w'))
    n=int(total*SR); rng=np.random.default_rng(story.get('seed',5)); tt=np.arange(n)/SR
    voice=np.zeros(n,np.float32)
    for a,s in zip(auds,starts): i=int(s*SR); voice[i:i+len(a)]+=a
    def add(buf,t0,seg,gain=1.0):
        i=int(t0*SR)
        if i>=len(buf) or i<0: return
        seg=seg[:len(buf)-i]; buf[i:i+len(seg)]+=seg*gain
    tone=lambda f,x:np.sin(2*np.pi*f*x)
    kick=lambda x:np.sin(2*np.pi*(48*x+70*(1-np.exp(-28*x))/28))*np.exp(-x*9)
    snare=lambda x:(np.diff(rng.standard_normal(len(x)),prepend=0)*0.5+tone(190,x)*0.3)*np.exp(-x*22)
    hat=lambda x:np.diff(rng.standard_normal(len(x)),prepend=0)*np.exp(-x*75)*0.35
    mid=lambda m:440*2**((m-69)/12)
    def bellsound(x,f0=196):
        parts=[(0.5,0.6,0.5),(1.0,1.0,0.8),(1.19,0.7,1.0),(1.56,0.6,1.3),(2.0,0.8,1.6),(2.51,0.35,2.2),(3.0,0.3,2.8),(4.1,0.2,3.5)]
        y=np.zeros(len(x))
        for r,a,dc in parts: y+=a*np.sin(2*np.pi*f0*r*x)*np.exp(-x*(0.9+dc*0.7))
        return y*np.minimum(x/0.004,1)
    def whoosh(dur=0.5):
        x=np.arange(int(dur*SR))/SR; y=sosfilt(butter(2,[400,4000],'bandpass',fs=SR,output='sos'),rng.standard_normal(len(x)))
        return y*(np.sin(np.pi*np.clip(x/dur,0,1))**2)*0.5
    heart=lambda x:tone(55,x)*np.exp(-x*18)
    def reverb(sig,decay=1.4,mix=0.25):
        L=int(decay*SR); ir=rng.standard_normal(L)*np.exp(-np.arange(L)/SR*(5.0/decay)); ir/=np.sqrt((ir**2).sum()); return sig*(1-mix)+fftconvolve(sig,ir)[:len(sig)]*mix*2.2
    def en_at(t0):
        for i,(a,b) in enumerate(span):
            if a<=t0<b: return energy[i]
        return energy[-1]
    chords=story.get('chords') or [[57,[57,60,64]],[53,[53,57,60]],[50,[50,53,57]],[52,[52,56,59]]]
    music=np.zeros(n,np.float32); kick_env=np.zeros(n,np.float32)
    for b in range(int(total/BEAT)+1):
        t0=b*BEAT; root,ch=chords[(b//4)%len(chords)]
        if t0<1.0: continue
        e=en_at(t0)
        if e>=2:
            add(music,t0,kick(np.arange(int(0.3*SR))/SR),0.9); i=int(t0*SR); m=min(int(0.18*SR),n-i); kick_env[i:i+m]=np.maximum(kick_env[i:i+m],np.linspace(1,0,m))
            if b%2==1: add(music,t0,snare(np.arange(int(0.25*SR))/SR),0.7)
            add(music,t0+HB,hat(np.arange(int(0.1*SR))/SR),0.8)
            for h in range(2):
                f=mid(root-12+(7 if (b%4==3 and h==1) else 0))
                add(music,t0+h*HB,(tone(f,np.arange(int(HB*SR))/SR)+0.4*tone(2*f,np.arange(int(HB*SR))/SR))*np.exp(-np.arange(int(HB*SR))/SR*4.5)*0.55,1.0)
        if e>=3:
            for s in range(4): add(music,t0+s*BEAT/4,snare(np.arange(int(0.12*SR))/SR),0.18+0.07*s)
            add(music,t0,heart(np.arange(int(0.4*SR))/SR),0.8)
        if e>=0:
            for s in range(4):
                note=ch[(b*4+s)%3]+12*((s%4==3)+1); f=mid(note); x=np.arange(int(0.35*SR))/SR
                add(music,t0+s*BEAT/4,(tone(f,x)+0.3*tone(2*f,x))*np.exp(-x*9)*(0.12 if e==0 else 0.22),1.0)
        if b%4==0:
            for nt in ch:
                f=mid(nt+12); x=np.arange(int(BEAT*4*SR))/SR
                add(music,t0,(tone(f,x)+tone(f*1.004,x))*np.minimum(x/0.3,1)*np.exp(-x*0.6)*0.05,1.0)
    music*=(1-0.5*kick_env)
    wn=sosfilt(butter(2,[120,900],'bandpass',fs=SR,output='sos'),rng.standard_normal(n))*(0.5+0.5*np.sin(2*np.pi*0.13*tt+1))*0.18
    music+=wn*0.6
    bells=np.zeros(n,np.float32)
    for h in hits: add(bells,h,bellsound(np.arange(int(4.0*SR))/SR),0.55)
    bells=reverb(bells,1.8,0.35) if hits else bells
    sfx=np.zeros(n,np.float32)
    for sh in shots[1:]: add(sfx,max(0,sh[1]-0.32),whoosh(0.42),0.55)
    vm=np.convolve(np.abs(voice),np.ones(int(0.12*SR))/int(0.12*SR),'same'); duck=1-0.5*np.clip(vm*7,0,1)
    mus=music/(np.max(np.abs(music))+1e-9)*0.5
    mix=mus*duck+bells*duck*0.8+sfx*0.7+voice*0.95
    mix*=np.clip(np.minimum(tt/0.3,(total-tt)/1.2),0,1)
    mix=np.tanh(mix*1.1); mix/=max(1,np.max(np.abs(mix))*1.01)
    sf.write(os.path.join(outdir,'mix.wav'),mix.astype(np.float32),SR)
    return total
