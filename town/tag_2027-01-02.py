"""2027-01-02: erster Tag mit neuer Engine (Kollisionen, Gelenke, Bildpruefung), 4 Shorts + 1 Meme-Short. Opener = Regel + verrueckter Moment im ersten Satz und ersten Bild, kein Beispielteil, Ende fuehrt zum Anfang."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
D='2027-01-02'
BASE=['shorts','inthistown','in this town','story','storytime','plot twist','animation','3d animation','blocky animation','cartoon','funny animals','fyp']
V=lambda v,p=1.0,s=1.0: dict(voice=v,pitch=p,speed=s)
END='\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.'
HT=' #inthistown #story #storytime #plottwist #animation #3danimation #cartoon #fyp #shorts'
LIKE=lambda t: dict(text=t,color='#ffd23f',size=100,y=330)
def mk(slug,at,meta,lines): save(f'{D}_town_{slug}',{**meta,'publish_at':at},lines)
# ================= A Gans ist die Polizei
me=dict(shirt='#ffcf3f',logo='T',hair='spiky',hairColor='#3a2415',skin='tan',pants='#2b6cb0',shoes='#ffffff')
cast={**folk,'me':me,'goose':dict(kind='goose',hat='cop')}
mk('a','2027-01-02T08:00:00Z',dict(title="In This Town, The Goose Is The Police 🚨 #shorts",topic="Goose is the police; grandma gets arrested on purpose because jail has a pool and pizza; kid only gets warnings, steals the hat and becomes the police",mood='chase',twist=8,music_changes=[[1,'silly'],[6,'spooky'],[8,'silly']],silence=[7],
 description="In this town, the goose is the police, and she just arrested my grandma. Then I saw what's inside that jail. Who would you arrest first, the goose or Grandma?"+END,tags=BASE+['funny story','goose'],caption="The goose arrested my grandma. Again. 🚨 Arrest A: the goose or B: Grandma?"+HT+" #funny",cast=cast),[
L("In this town, the goose is the police! And she just arrested my grandma!",S('street',cam('mid',None,'zoom'),[A('grandma',-1,0,'handsup','shock',ry=25),A('goose',1.2,.5,'angry','angry',ry=-45,scale=1.15)],time='day',sfx=['boom','siren'],shake=.5,big=dict(text='ARRESTED!'))),
L("For jaywalking. In slippers.",S('road',cam('wide',None),[A('grandma',0,0,'walk','smug',ry=90,x=[-2,.6]),A('goose',2.5,.2,'idle','angry',ry=-70)],sfx=['pop'])),
L("But Grandma didn't cry. She winked at me. And she'd already packed a suitcase.",S('street',cam('close',0),[A('grandma',0,0,'wave','smug')]),S('street',cam('mid',None),[A('grandma',-.8,0,'idle','happy',ry=20)],[O('suitcase',.9,.2)],sfx=['ding'])),
L("Next day, the goose got my teacher. For chewing too loud.",S('school',cam('mid',None),[A('teacher',-1.1,0,'handsup','laugh',ry=30),A('goose',1.2,.4,'angry','angry',ry=-50)],sfx=['siren'])),
L("She screamed, finally!",S('school',cam('close',0,'zoom'),[A('teacher',0,0,'cheer','laugh')],sfx=['cheer'])),
L("By Friday, half the town was in jail. So I went to break Grandma out.",S('street',cam('wide',0),[A('me',0,0,'idle','scared',look=[.5,0])],time='sunset'),S('street',cam('mid',0),[A('me',0,0,'creep','scared',ry=90,x=[-1,1])],time='night',vignette=.5)),
L("I opened the door. And I saw...",S('jail',cam('close',0,'zoom'),[A('me',0,0,'idle',['neutral','shock'])],time='spooky',vignette=.5,sfx=['door',['riser',.4]]),post=.35),
L("A swimming pool! Pizza! Grandma on the dance floor!",S('jail',cam('wide',None,'pull'),[A('grandma',-.9,1.0,'dance','laugh'),A('teacher',1.3,.7,'dance','laugh')],[O('pool',0,-2.6),O('pizza',-2.5,.9),O('pizza',2.7,.9)],fx='confetti',time='inside',flash=1,sfx=['boom','cheer'])),
L("Jail is the best place in town. They all got arrested on purpose!",S('jail',cam('mid',0),[A('me',0,.4,'idle','shock')],time='inside',sfx=['ding'])),
L("I wanted in. So I jumped on the flowers. Right in front of her.",S('park',cam('wide',None),[A('me',-1.1,.3,'jump','smug',ry=30),A('goose',1.4,.3,'idle','angry',ry=-50)],[O('flower',-1.9,1.2,scale=.7)],sfx=['boing',['boing',.8]])),
L("She stared at me. She wrote a ticket. It said... warning.",S('park',cam('close',0),[A('goose',0,0,'idle','smug')]),S('park',cam('mid',0),[A('me',0,0,'hold','cry',hold=dict(o='paper',text='WARNING',scale=.5,y=1.3,z=1.15))],sfx=['wah'],big=dict(text='WARNING',color='#ffd23f',size=150))),
L("A warning! So I did the worst thing I could think of. I stole her hat.",S('park',cam('wide',None),[A('me',0,0,'run','laugh',ry=90,x=[-1.8,1.6]),A('goose',-2.2,1.6,'run','shock',ry=90,x=[-3.4,-.6],look_=dict(hat=None))],shake=.3,sfx=['whoosh'])),
L("I put it on. And the whole town saluted. Uh oh.",S('townhall',cam('wide',None,'pull'),[A('me',0,1.2,'idle','shock',look_=dict(hat='cop')),A('baker',-2,-.6,'wave','happy',ry=20),A('runner',2,-.6,'wave','happy',ry=-20)],sfx=['ding','boom'])),
L("Who do I arrest first? A, the goose. Or B, Grandma?",S('townhall',cam('mid',None),[A('me',0,.9,'point','smug',look_=dict(hat='cop')),A('goose',-1.9,0,'idle','scared',ry=30,look_=dict(hat=None)),A('grandma',1.9,-.3,'handsup','laugh',ry=-20)],sfx=['siren'],big=LIKE("A or B?"))),
])
# ================= B Hund hat zehn Woerter
me=dict(shirt='#5ec8ff',logo='K',hair='long',hairColor='#3a2415',lash=1,skin='brown',pants='#7b5cff',shoes='#ffffff')
cast={**folk,'me':me,'dog':dict(kind='dog',voice=V('am_onyx',.95,.9)),'d2':dict(kind='dog',color='#8a8f9c',voice=V('am_puck',1.2,1.15)),'d3':dict(kind='dog',color='#f4f4f4',color2='#c9ced8',voice=V('am_puck',1.1,1.1))}
T=lambda a,b: dict(tag=[str(a),str(b)],tagcolor='#ffd23f')
mk('b','2027-01-02T10:00:00Z',dict(title="In This Town, Every Dog Gets Ten Words 🐶 #shorts",topic="Every dog can speak exactly ten words in its life; mine stayed silent six years, uses nine to comfort me and saves the last one: run",mood='sweet',twist=12,music_changes=[[1,'silly'],[3,'sweet'],[12,'spooky']],silence=[11,13],
 description="In this town, every dog gets exactly ten words. Mine stayed silent for six years. Then he used them all in one night. Would you open the door, or trust the dog?"+END,tags=BASE+['dog','talking dog','scary story'],caption="My dog saved his last word for six years. 🐶 A: open the door or B: trust him?"+HT+" #scarystory",cast=cast),[
L("In this town, dogs can talk! But each dog only gets ten words. Ever.",S('street',cam('face',0,'zoom'),[A('d2',0,0,'sit','shock',ry=-10,noblink=1,**T(10,9))],sfx=['boom','pop'],flash=1)),
L("Ball! Ball! Ball! Ball!",S('park',cam('mid',0),[A('d2',0,0,'jump','laugh',ry=-15,tag=['9','8','7','6','5'],tagcolor='#ffd23f')],sfx=['tick',['tick',.5],['tick',1.0],['tick',1.5]]),who='d2'),
L("Most dogs waste them in one minute. But mine? Six years. Not a single word.",S('park',cam('wide',None),[A('d2',-1.4,0,'sit','sad',ry=20,**T(1,0)),A('d3',1.4,0,'sit','sad',ry=-20,tag='0',tagcolor='#ff4655')],sfx=['wah']),S('street',cam('mid',None),[A('me',-1,0,'idle','sad',ry=40),A('dog',1.1,.2,'sit','neutral',ry=-25,tag='10',tagcolor='#ffd23f')])),
L("I begged him. Say my name! Say anything!",S('room',cam('mid',None),[A('me',-1.1,0,'handsup','cry',ry=60),A('dog',1.1,.2,'sit','neutral',ry=-40,tag='10',tagcolor='#ffd23f')],time='inside',sfx=['pop'])),
L("He just sat there. Every night. Watching my bedroom door.",S('room',cam('wide',None),[A('dog',.5,.9,'sit','neutral',ry=75,look=[0,0])],[O('bed',-2.3,-.6),O('door',3.4,-3.9)],time='night',vignette=.4)),
L("I thought he didn't like me.",S('room',cam('close',0),[A('me',0,0,'idle','sad')],time='night',sfx=[['wah',.3]])),
L("Then last night I was crying. And he opened his mouth.",S('room',cam('mid',None),[A('me',-1,0,'cry','cry',ry=40),A('dog',1.2,.2,'sit','neutral',ry=-50,tag='10',tagcolor='#ffd23f')],time='night',vignette=.4),post=.25),
L("I hear you.",S('room',cam('close',0),[A('dog',0,0,'sit','love',ry=-12,tag=['9','8','7'],tagcolor='#ffd23f')],time='night',vignette=.35,sfx=['tick']),who='dog',post=.25),
L("I always stay.",S('room',cam('mid',None),[A('me',-1,0,'idle',['cry','shock'],ry=40),A('dog',1.2,.2,'sit','love',ry=-50,tag=['6','5','4'],tagcolor='#ffd23f')],time='night',vignette=.35,sfx=['tick']),who='dog',post=.2),
L("Best friend. Ever.",S('room',cam('close',0),[A('dog',0,0,'sit','happy',ry=12,tag=['3','2','1'],tagcolor='#ffd23f')],time='night',vignette=.35,fx='hearts',fxat=[0,1.6,0],sfx=['tick']),who='dog',post=.15),
L("I hugged him so hard. He had one word left.",S('room',cam('mid',None),[A('me',-.9,0,'hug','love',ry=80),A('dog',.9,.1,'sit','love',ry=-70,tag='1',tagcolor='#ff4655')],time='night',vignette=.35,sfx=['sparkle'])),
L("He saved it for six years. Then he turned. And looked at my door.",S('room',cam('wide',None,'push'),[A('me',-1.8,.2,'idle','neutral',ry=50),A('dog',.2,.5,'sit','scared',ry=70,tag='1',tagcolor='#ff4655',look=[0,0])],[O('door',2.8,-3.9)],time='night',vignette=.6,sfx=['heartbeat',['heartbeat',1.1]]),post=.3),
L("Run!",S('room',cam('face',0,'zoom'),[A('dog',0,0,'idle','scared',noblink=1)],time='spooky',vignette=.5,flash=1,shake=.9,sfx=['boom'],big=dict(text='RUN!')),who='dog',post=.35),
L("The handle is moving.",S('room',cam('mid',None,'push'),[A('me',-1.2,1.4,'scared','scared',ry=140)],[O('door',1.3,-3.6)],time='spooky',vignette=.65,sfx=['door','heartbeat']),post=.2),
L("A, open it? Or B, trust my dog? Quick!",S('room',cam('mid',None),[A('me',-1,0,'scared','scared',ry=15),A('dog',1.1,.2,'scared','scared',ry=-15)],time='spooky',vignette=.5,sfx=['riser'],big=LIKE("A or B?"))),
])
# ================= C Katzen leiten die Schule
me=dict(shirt='#2ec4b6',logo='L',hair='short',hairColor='#c9682c',skin='light',pants='#3a3f55',shoes='#ffffff')
cast={**folk,'me':me,'cat':dict(kind='cat',glasses=1,voice=V('af_bella',.85,.95)),'c2':dict(kind='cat',color='#8a8f9c',color2='#f4f4f4'),'c3':dict(kind='cat',color='#3a3f4c',color2='#8a8f9c')}
EYES=lambda x=3.2,y=2.4,z=-4.0: O('eye2',x,z,y=y)
mk('c','2027-01-02T12:00:00Z',dict(title="In This Town, Cats Run The School 🐱 #shorts",topic="Cats are the teachers; they teach staring at the corner; something in the corner only moves when nobody looks; cats hold it there by staring",mood='silly',twist=8,music_changes=[[6,'spooky']],silence=[5,7],
 description="In this town, cats run the school, and mine just gave me an F. Then I learned why cats stare at empty corners. Would you keep staring, or look away?"+END,tags=BASE+['cat','funny cat','scary story'],caption="Now you know why cats stare at nothing. 🐱 A: keep staring or B: look away?"+HT+" #scarystory",cast=cast),[
L("In this town, cats run the school! And mine just gave me an F!",S('class',cam('mid',None,'zoom'),[A('me',-1,0,'hold','shock',ry=20,hold=dict(o='paper',text='F',ink='#e5383b',scale=.55,y=1.2,z=1.15)),A('cat',1.2,.3,'sit','smug',ry=-35,scale=1.25)],setopt=dict(board='MEOW = A+'),sfx=['boom','wah'],shake=.4)),
L("Lesson one. Push something off the table. Slowly. Look them in the eyes.",S('class',cam('mid',None),[A('cat',-.9,-.3,'point','smug',ry=40,y=1.42,scale=.9)],[O('table',-.4,-.3,w=3.4),O('vase',1.0,-.1,y=[1.45,0],x=[.5,1.75],rz=[0,-95],t0=1.3,dur=.6,ease='in',scale=.9)],sfx=[['thud',1.85],['freeze',1.9]])),
L("Lesson two. Nap. I snored. Minus ten points.",S('class',cam('wide',None),[A('c2',-1.5,0,'lie','sleepy',ry=30),A('me',1.3,-.4,'sit','sleepy',ry=-10)],sfx=[['wah',1.0]])),
L("Lesson three. Stare at the corner. And never, ever look away.",S('class',cam('wide',None),[A('cat',-1.7,0,'sit','neutral',ry=120,look=[0,0],noblink=1),A('c2',0,.5,'sit','neutral',ry=120,look=[0,0],noblink=1),A('c3',1.7,.9,'sit','neutral',ry=120,look=[0,0],noblink=1)],sfx=['ding'])),
L("I asked why. Nobody answered. I stared for an hour. Then my nose itched.",S('class',cam('close',0),[A('me',0,0,'idle',['neutral','sad'],noblink=1,ry=10)],sfx=['tick',['tick',.5],['tick',1.0],['tick',1.5]])),
L("I looked away. For one second.",S('class',cam('face',0),[A('me',0,0,'idle','neutral',ry=[0,-35])],time='night',vignette=.4),post=.3),
L("And every cat in the room screamed.",S('class',cam('wide',None,'zoom'),[A('cat',-1.6,.3,'scared','shock'),A('c2',0,.8,'scared','shock'),A('c3',1.6,.3,'scared','shock')],time='spooky',flash=1,shake=.9,sfx=['boom','siren'],big=dict(text='MEOOOW!'))),
L("Something in the corner had moved.",S('class',cam('wide',None,'push',x=1.6),[A('me',0,.8,'scared','scared',ry=150)],[EYES(2.9,2.6,-3.6)],time='spooky',vignette=.75,sfx=['heartbeat',['riser',.3]]),post=.35),
L("Cats don't stare at nothing. They're holding it there.",S('class',cam('close',0,'zoom'),[A('cat',0,0,'sit','neutral',noblink=1)],time='spooky',vignette=.5,sfx=['boom'])),
L("It only moves when nobody's looking.",S('class',cam('mid',None),[A('me',-.9,.7,'idle','scared',ry=155)],[O('eye2',1.5,-2.6,y=2.6,x=[2.4,1.3],z=[-3.8,-2.2],scale=[.8,1.2])],time='spooky',vignette=.75,sfx=['heartbeat',['heartbeat',.9]])),
L("The teacher handed me a coffee. Your turn, she said. Night shift.",S('class',cam('mid',None),[A('cat',-1,.2,'sit','neutral',ry=40,scale=1.2),A('me',1.1,0,'hold','shock',ry=-35,hold=dict(o='bowl',scale=.45,y=1.3,z=1.1))],time='night',vignette=.4,sfx=['ding'])),
L("That was Monday. I haven't blinked since.",S('class',cam('face',0,'push'),[A('me',0,0,'freeze','shock',noblink=1)],time='night',vignette=.5,sfx=['tick',['tick',.6],['tick',1.2]])),
L("And now you've seen it too. So it knows you. ",S('class',cam('mid',None,'zoom'),[],[O('eye2',0,0,y=2.3,scale=1.6)],time='spooky',vignette=.8,sfx=['boom']),post=.2),
L("A, keep staring? Or B, look away? Choose fast!",S('class',cam('mid',None),[A('me',-.9,0,'point','scared'),A('cat',1.1,.3,'sit','shock',noblink=1)],time='night',vignette=.45,sfx=['riser'],big=LIKE("A or B?"))),
])
# ================= D Huehner nicht zaehlen
me=dict(shirt='#3a86ff',logo='J',hat='beanie',skin='light',pants='#8a5a34',shoes='#e8453c')
CH=lambda c,x,z,an='idle',f='neutral',**k: A(c,x,z,an,f,**k)
cast={**folk,'me':me,'ch':dict(kind='chicken'),'cb':dict(kind='chicken',color='#c98a4b'),'cap':dict(kind='chicken',hat='cap',hatColor='#ff7a1a'),'mech':dict(kind='chicken',hat='beanie',color='#9cc4ff'),
 'joe':dict(shirt='#c4483c',pants='#3f5fa8',hat='cap',hatColor='#e0c060',skin='tan',beard='#8a8f9c',hair='short',belly=1,voice=V('am_fenrir',.95,1.0)),
 'o1':dict(shirt='#7a5a3c',pants='#4a3a2c',hat='top',skin='light',stache='#3a2a1a'),'o2':dict(shirt='#6a5a7c',dress='#6a5a7c',hair='bun',hairColor='#5a3a22',skin='tan'),'o3':dict(shirt='#556b4a',pants='#3a3428',hat='crown',skin='brown',beard='#3a2a1a')}
mk('d','2027-01-02T14:00:00Z',dict(title="In This Town, Never Count The Chickens 🐔 #shorts",topic="Whoever counts the chickens becomes one; counting backwards undoes it; the original twelve chickens are people from long ago",mood='spooky',twist=8,music_changes=[[6,'silly'],[8,'spooky'],[10,'chase'],[12,'spooky']],silence=[7],
 description="In this town, you never count the chickens. I counted thirteen. Then Mom gave me a bowl of corn. Should Farmer Joe stop at twelve, or count to zero?"+END,tags=BASE+['chicken','scary story'],caption="I counted the chickens. Big mistake. 🐔 A: stop at twelve or B: count to zero?"+HT+" #scarystory",cast=cast),[
L("In this town, you never count the chickens! I just did. And now there's one too many!",S('farm',cam('wide',None,'zoom'),[A('me',0,1.3,'handsup','shock'),CH('ch',-2.4,-.4,f='evil'),CH('cb',-.9,-1.2,f='evil'),CH('cap',.9,-1.2,f='evil'),CH('ch',2.4,-.4,f='evil')],time='sunset',sfx=['boom','riser'],shake=.5,big=dict(text='13?!'))),
L("Farmer Joe said twelve. Always twelve. I counted thirteen.",S('farm',cam('mid',None),[A('joe',-1.1,0,'idle','scared',ry=35),A('me',1.1,0,'point','neutral',ry=-30)],time='sunset',sfx=['ding'])),
L("And one of them was wearing my neighbor's cap.",S('farm',cam('close',0,'zoom'),[CH('cap',0,0,f='scared')],time='sunset',sfx=['pop'])),
L("Funny. Nobody has seen my neighbor since Tuesday.",S('street',cam('mid',0),[A('me',0,0,'idle',['neutral','scared'])],time='sunset',vignette=.35,sfx=[['riser',.5]])),
L("I ran home. I washed my hands. And a feather fell out of my sleeve.",S('street',cam('wide',None),[A('me',0,0,'run','scared',ry=90,x=[-1.8,1.6])],time='night',sfx=['whoosh']),S('kitchen',cam('close',0),[A('me',0,0,'idle','shock',look=[0,.25])],time='night',sfx=['pop'])),
L("Mom, I'm hungry, I said. She gave me a bowl of corn.",S('kitchen',cam('mid',None),[A('mom',-1,0,'hold','happy',ry=45,hold=dict(o='bowl',scale=.6,y=1.3,z=1.1)),A('me',1.2,0,'idle','neutral',ry=-45)],time='inside',sfx=['pop'])),
L("It was delicious.",S('kitchen',cam('close',0),[A('me',0,0,'eat','love')],time='inside',sfx=['ding']),pre=.1,post=.4),
L("You don't find the extra chicken. You become it.",S('room',cam('mid',None,'zoom'),[CH('mech',0,.8,f='shock')],[O('mirror',0,-2.4)],time='spooky',flash=1,vignette=.5,sfx=['boom'])),
L("Then I had an idea. If counting up made chickens... count backwards!",S('farm',cam('mid',None),[A('mech',-1,.3,'fly','shock',ry=40,scale=1.2),A('joe',1.1,0,'idle','shock',ry=-35)],time='day',sfx=['ding'])),
L("Fourteen! Thirteen!",S('farm',cam('mid',None),[A('joe',0,0,'pointup','angry')],time='day',shake=.3,sfx=['thud',['thud',.6]]),who='joe'),
L("Pop! I had hands again! My neighbor did too!",S('farm',cam('mid',None),[A('me',-1,0,'cheer','laugh'),A('runner',1.1,0,'cheer','laugh')],time='day',fx='confetti',flash=1,sfx=['pop','cheer'])),
L("But Farmer Joe didn't stop at twelve.",S('farm',cam('close',0,'zoom'),[A('joe',0,0,'pointup','neutral')],time='sunset',vignette=.4,sfx=['heartbeat']),post=.1),
L("Eleven. Ten. Nine.",S('farm',cam('wide',None,'push'),[A('joe',-1.1,1.5,'pointup','shock',ry=160),CH('ch',.5,-1.2,f='evil'),CH('cb',1.6,-.3,f='evil'),CH('ch',2.7,-1.2,f='evil')],time='spooky',vignette=.5,sfx=['heartbeat',['heartbeat',.9]]),who='joe',post=.2),
L("And three strangers stood up. In very, very old clothes.",S('farm',cam('wide',None,'pull'),[A('o1',-2,0,'idle','neutral',look=[0,0]),A('o3',0,-.6,'idle','evil',look=[0,0]),A('o2',2,0,'idle','neutral',look=[0,0])],time='spooky',vignette=.6,fx='smoke',fxat=[0,.5,0],sfx=['boom','riser'])),
L("Should he A, stop? Or B, count to zero?",S('farm',cam('mid',None),[A('me',-1,.2,'shrug','scared',ry=15),A('joe',1.1,0,'pointup','scared',ry=-15)],time='spooky',vignette=.45,sfx=['tick',['tick',.5],['tick',1.0]],big=LIKE("A or B?"))),
])
# ================= M Meme: Hase ignoriert alle
me=dict(shirt='#ff5fa2',logo='C',hair='pigtails',hairColor='#e8c15a',lash=1,skin='light',pants='#3a3f55',shoes='#ffffff',voice=V('af_sky',1.12,1.05))
cast={**folk,'me':me,'hare':dict(kind='hare'),'mayor':dict(shirt='#2b2f3d',tie='#c0273d',hat='top',skin='light',stache='#8a8f9c',belly=1,pants='#2b2f3d',voice=V('am_fenrir',.95,1.1)),'all':dict(voice=V('am_michael',1.05,1.1))}
CB=dict(o='cabbage',scale=.75,y=1.1,z=1.15)
mk('m','2027-01-02T16:00:00Z',dict(format='meme',title="In This Town, Petryk Ignores EVERYONE 🐰🥬 #shorts",topic="Meme: hare Petryk ignores every call for cabbage while washing his ears; he only reacts when someone whispers that the cabbage is gone, then dances",mood='silly',twist=6,music_changes=[[4,'chase'],[6,'spooky'],[8,'silly']],silence=[5,7],
 description="Petryk! Cabbage! Nobody in this town can make him look. Until somebody whispers. Be honest, who in your life is Petryk?\n\nOriginal animated parody of the rabbit-and-cabbage meme. Blocky 3D animation and voices made with AI and code.",tags=['shorts','petryk','petryk meme','patrick rabbit meme','rabbit meme','funny animals','meme','funny','animation','3d animation','in this town','blocky animation'],caption="Petryk. Cabbage. PETRYK. 🐰🥬 Tag your Petryk. #petryk #meme #funny #rabbit #animation #shorts",cast=cast),[
L("In this town, nobody can make Petryk look! Petryk! Cabbage!",S('yard',cam('mid',None,'zoom'),[A('hare',.9,.5,'groom','smug',ry=15,look=[0,0]),A('me',-1.2,0,'hold','happy',ry=45,hold=CB)],sfx=['boom'])),
L("Nothing. He's washing his ear.",S('yard',cam('close',0),[A('hare',0,0,'groom','sleepy')],sfx=[['wah',.3]])),
L("Petryk! Cabbage!",S('yard',cam('mid',None),[A('mayor',-1.3,-.2,'hold','angry',ry=45,hold=dict(o='megaphone',scale=.6,y=1.5,z=1.1)),A('hare',1.1,.5,'groom','smug',ry=10,look=[0,0])],shake=.8,sfx=['boom']),who='mayor'),
L("Nothing. Other ear.",S('yard',cam('close',0,'pull'),[A('hare',0,0,'groom','smug',ph=.4,ry=-12)],sfx=[['wah',.3]])),
L("Petryk!",S('yard',cam('wide',None,'pull'),[A('baker',-2.1,-1.2,'handsup','angry'),A('runner',1.0,-1.9,'handsup','angry'),A('mayor',2.9,-.6,'handsup','angry',ry=-20),A('hare',-.2,1.3,'groom','smug',ry=5,look=[0,0])],shake=1,shakedecay=0,sfx=['siren','boom'],big=dict(text='PETRYK!!!')),who='all'),
L("He yawned.",S('yard',cam('face',0),[A('hare',0,0,'lie',['sleepy','laugh'],faceat=.2)],sfx=['ding']),pre=.15,post=.25),
L("So I whispered. Fine. I'll eat it myself.",S('yard',cam('close',0),[A('me',0,0,'hold','smug',hold=dict(o='cabbage',scale=.6,y=1.0,z=1.15))]),speed=1.0,gain=.8,post=.2),
L("He heard that.",S('yard',cam('face',0,'zoom'),[A('hare',0,0,'idle','evil',ry=[70,0],dur=.3,noblink=1)],time='spooky',vignette=.5,flash=1,shake=.6,sfx=['boom','riser']),pre=.45,post=.3),
L("Oh no. He's doing the dance!",S('yard',cam('mid',None,'none'),[A('hare',0,.4,'dance','laugh')],[O('cabbage',-1.5,0),O('cabbage',1.5,0)],fx='confetti',sfx=['cheer']),post=1.6),
L("Okay. Again. Petryk! Cabbage!",S('yard',cam('mid',None),[A('hare',.9,.5,'groom','smug',ry=15,look=[0,0]),A('me',-1.2,0,'hold','happy',ry=45,hold=CB)],sfx=['pop'],big=LIKE("TAG YOUR PETRYK")),post=.3),
])
