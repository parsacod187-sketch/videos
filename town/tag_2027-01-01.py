"""Stories vom 2027-01-01 (A: Taube entscheidet ueber Strassenueberqueren, Essen-Dieb; B: Gute-Nacht zur Strassenlampe, Waechter-Lampen; C: Kompliment wird Kuchen, Nachbar fluestert)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
D='2027-01-01'
TAGS_F=['shorts','inthistown','in this town','story','storytime','funny story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
TAGS_S=['shorts','inthistown','in this town','story','storytime','scary story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
def mk(slug,meta,lines):
    lines[0],lines[1]=lines[1],lines[0]   # Regel-Zeile zuerst, Hook als Zeile 1
    save(f'{D}_town_{slug}',meta,lines)
V=lambda v,p=1.0,s=1.0: dict(voice=v,pitch=p,speed=s)
def vo(c):
    return {**c,'bully':{**c['bully'],'voice':V('am_michael',1.05,1.1)},'grandma':{**c['grandma'],'voice':V('af_bella',.92,.98)},'baker':{**c['baker'],'voice':V('af_sky',1.0,1.05)},'teacher':{**c['teacher'],'voice':V('af_heart',1.0,1.05)}}
END='\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.'
HT=' #inthistown #story #storytime #plottwist #animation #3danimation #cartoon #fyp #shorts'
FD=lambda s=.5,y=.95,z=1.1: dict(o='food',scale=s,y=y,z=z)
# ================= A: ask the pigeon (silly, Tier)
me=dict(shirt='#2a9d8f',logo='B',hair='spiky',hairColor='#2a1c18',skin='tan',pants='#ffd23f',shoes='#ffffff')
cast=vo({**folk,'me':me,'gus':dict(kind='pigeon')})
mk('a',dict(title="In This Town, You Must Ask The Pigeon Before Crossing 🐦 #shorts",topic="You must ask the pigeon before crossing the street; one coo means go; it only blocks people carrying food; the pigeon is a snack thief with a crumb nest behind the bench; a backpack hides the birthday cake",mood='silly',twist=10,music_changes=[[6,'chase'],[10,'silly'],[20,'spooky']],silence=[9],
 description="In this town, you must ask the pigeon before you cross the street. It blocked my birthday cake. Then I saw what it really wanted. Would you share the cake, or call the seagulls?"+END,
 tags=TAGS_F,caption="A pigeon just blocked my birthday cake. 🐦 Would you SHARE the cake or call the SEAGULLS? Comment A or B!"+HT+" #funny",cast=cast),[
L("A pigeon just blocked my own birthday party.",S('street',cam('wide',None,'push'),[A('me',-1.5,.4,'hold','sad',ry=40,hold=dict(o='cake',scale=.6,y=.95,z=1.1)),A('gus',1.3,.4,'idle','smug',ry=-50,scale=1.4)],time='day',sfx=['pop',['wah',.6]])),
L("In this town, you must ask the pigeon before you cross.",S('street',cam('wide',None),[A('teacher',-1.7,0,'point','happy',ry=40),A('gus',1.4,.3,'idle','smug',ry=-50,scale=1.3)],time='day',sfx=[['ding',.3]])),
L("One coo means go. Two coos means wait.",S('street',cam('mid',None),[A('girl',-1.3,0,'wave','happy',ry=60),A('gus',1.3,.3,'idle','happy',ry=-60,scale=1.3)],time='day',sfx=['pop',['pop',.7]])),
L("The teacher waited an hour. She ate lunch on the curb.",S('street',cam('mid',None),[A('teacher',0,.2,'sit','sad',ry=20,hold=FD())],[O('bench',-2.4,-2.6)],time='day',sfx=[['wah',.4]])),
L("The baker waited two. Her bread went stale.",S('street',cam('mid',None),[A('baker',-1,0,'hold','sad',ry=60,hold=FD(.55)),A('gus',1.3,.3,'idle','smug',ry=-60,scale=1.3)],time='day',sfx=['pop',['pop',.6]])),
L("I'm ten. Today's my birthday. Mom's cake waits across the street.",S('street',cam('wide',0),[A('me',-1.6,.4,'hold','happy',ry=40,hold=dict(o='cake',scale=.6,y=.95,z=1.1)),A('mom',1.6,-2,'wave','happy',ry=-20)],time='day',sfx=['pop']),S('street',cam('mid',0),[A('me',0,.2,'hold','happy',hold=dict(o='cake',scale=.6,y=.95,z=1.1))],time='day')),
L("I asked nicely. Coo, coo. Two coos.",S('street',cam('mid',None),[A('me',-1.2,0,'hold','sad',ry=60,hold=dict(o='cake',scale=.6,y=.95,z=1.1)),A('gus',1.3,.3,'idle','smug',ry=-60,scale=1.3)],time='day',sfx=['pop',['pop',.6],['wah',1.0]])),
L("The runner asked, holding a sandwich. Two coos. Nope.",S('street',cam('mid',None),[A('runner',-1.2,0,'hold','sad',ry=60,hold=FD()),A('gus',1.3,.3,'idle','smug',ry=-60,scale=1.3)],time='day',sfx=['pop',['pop',.6]])),
L("Then the girl with empty hands asked. One coo. She skipped across.",S('street',cam('wide',None,'left'),[A('girl',-1.2,0,'walk','happy',ry=90,x=[-1.6,1.8]),A('gus',1.5,-.8,'idle','happy',ry=-30,scale=1.3)],time='day',sfx=['pop',['whoosh',.8]])),
L("Wait. Why did she get a yes?",S('street',cam('close',0),[A('me',0,0,'idle','shock')],time='day',sfx=[['riser',.1]]),post=.3),
L("Everyone the pigeon blocked was holding food.",S('street',cam('wide',None,'pull'),[A('teacher',-2.1,-.6,'hold','shock',hold=FD(.5)),A('baker',-.7,-1,'hold','shock',hold=FD(.5)),A('runner',.7,-.6,'hold','shock',hold=FD(.5)),A('me',2.1,-.8,'hold','shock',hold=dict(o='cake',scale=.55,y=.95,z=1.1))],time='day',flash=1,sfx=['boom','ding'],big=dict(text='FOOD!',color='#ffd23f'))),
L("It's not a crossing guard. It's a snack thief.",S('street',cam('close',0,'zoom'),[A('gus',0,0,'idle','evil',scale=1.6)],time='day',sfx=['pop'])),
L("I peeked behind the bench. A nest made of crumbs. Forty years of crumbs.",S('park',cam('wide',None,'left'),[A('me',-1.6,.5,'creep','shock',ry=60)],[O('bench',.4,-2.6),O('cake',1.8,-3.2,scale=.8),O('cake',2.6,-3.6,scale=.7),O('food',.8,-1.4,scale=.8)],time='day',sfx=['pop'])),
L("Sixty cupcakes. One golden pretzel. A pigeon with a tiny crown.",S('park',cam('mid',None),[A('gus',0,.2,'idle','evil',scale=1.5,y=.2)],[O('cake',-1.6,-1.6,scale=.7),O('cake',1.6,-1.6,scale=.7)],time='day',sfx=['ding'])),
L("So I made a plan. I hid the cake in my backpack.",S('street',cam('mid',0),[A('me',0,.3,'idle','smug',ry=150)],time='day',sfx=['pop'])),
L("I showed the pigeon my empty hands. Please, may I cross?",S('street',cam('mid',None),[A('me',-1.2,0,'handsup','happy',ry=60),A('gus',1.3,.3,'idle','smug',ry=-60,scale=1.3)],time='day',sfx=['pop'])),
L("It squinted at me. Coo. One coo! I marched across.",S('street',cam('wide',None,'left'),[A('me',-1.4,0,'walk','laugh',ry=90,x=[-1.8,1.8]),A('gus',1.4,-.8,'idle','shock',ry=-30,scale=1.3)],time='day',sfx=['ding',['whoosh',.8]])),
L("Mom lit the candles. The whole town sang to me.",S('kitchen',cam('wide',None),[A('me',0,.3,'cheer','happy'),A('mom',-1.9,-.2,'cheer','happy'),A('grandma',1.9,-.2,'cheer','happy')],[O('cake',0,-.8,scale=.9)],time='inside',fx='confetti',sfx=['cheer'])),
L("Best birthday ever. Then the window went dark.",S('kitchen',cam('mid',0),[A('me',0,.3,'idle','scared'),A('mom',-1.8,-.2,'idle','shock',ry=30)],time='night',vignette=.45,sfx=[['riser',.1]])),
L("Forty pigeons. Every one of them staring at the cake.",S('kitchen',cam('wide',None,'pull'),[A('gus',-1.8,-.5,'idle','evil',scale=1.3),A('gus',0,-1.5,'idle','evil',scale=1.2),A('gus',1.8,-.5,'idle','evil',scale=1.3),A('me',0,1.2,'handsup','scared')],time='night',vignette=.5,shake=.2,sfx=['boom',['riser',.2]]),post=.4),
L("Their leader wore a tiny crown. Cooo, it said. Hand it over.",S('kitchen',cam('close',0,'zoom'),[A('gus',0,0,'idle','evil',scale=1.7)],time='night',vignette=.5,sfx=['heartbeat']),post=.4),
L("Would you share the cake, or call the seagulls? Comment A or B!",S('kitchen',cam('mid',0),[A('me',0,.3,'point','smug')],time='night',sfx=['pop'],big=dict(text="Like if you'd share!",color='#ffd23f',size=100,y=330))),
])
# ================= B: goodnight streetlamp (spooky)
me=dict(shirt='#f4a261',logo='G',hair='pigtails',hairColor='#3a2415',lash=1,skin='dark',pants='#264653',shoes='#ffffff')
HAT=dict(skin='#2a2438',shirt='#15121f',pants='#15121f',shoes='#15121f',hat='top',tie='#15121f',voice=V('am_onyx',.78,.88))
cast=vo({**folk,'me':me,'tall':HAT})
LAMPS=lambda: [O('lamp',-2.6,-2.6,scale=1.3),O('lamp',2.6,-2.6,scale=1.3)]
EH=lambda: O('house',0,-9,scale=1.6)
mk('b',dict(title="In This Town, You Must Say Goodnight To Your Streetlamp 🌙 #shorts",topic="You must say goodnight to your streetlamp; all lamps lean toward the empty house because they guard it; goodnight is the password; a tall man in a hat only comes when somebody forgets",mood='spooky',twist=9,music_changes=[[6,'sweet'],[9,'spooky'],[18,'chase']],silence=[8],
 description="In this town, you must say goodnight to your streetlamp. Last night I forgot. The lamp went dark and the empty house opened its door. Would you say goodnight back, or run?"+END,
 tags=TAGS_S,caption="I forgot to say goodnight to my streetlamp. Then the empty house opened. 🌙 Would you SAY IT BACK or RUN? Comment A or B!"+HT+" #scarystory",cast=cast),[
L("My streetlamp just went dark. And the empty house opened its door.",S('street',cam('wide',None,'push'),[A('me',-1.3,.8,'scared','scared',ry=30)],[O('lamp',-2.6,-1.6,scale=1.3),EH()],time='night',vignette=.55,sfx=[['riser',.2],'boom'])),
L("In this town, you must say goodnight to your streetlamp.",S('street',cam('wide',None),[A('baker',-1.7,0,'wave','happy',ry=40),A('teacher',1.7,0,'wave','happy',ry=-40)],[O('lamp',-.2,-3,scale=1.3)],time='sunset',sfx=[['ding',.3]])),
L("Goodnight, lamp. It glows a little warmer. Every evening.",S('street',cam('mid',None),[A('grandma',-1.1,0,'wave','love',ry=50)],[O('lamp',1.4,-.4,scale=1.4)],time='sunset',fx='sparkle',sfx=['sparkle'])),
L("The runner even salutes his. The baker hums a song.",S('street',cam('mid',None),[A('runner',-1.3,0,'wave','happy',ry=60),A('baker',1.4,0,'idle','love',ry=-60)],[O('lamp',.1,-2.8,scale=1.3)],time='sunset',sfx=['pop'])),
L("I'm ten. I've never skipped it. Not once.",S('street',cam('close',0),[A('me',0,0,'wave','happy')],[O('lamp',1.3,-1.4,scale=1.5)],time='sunset',sfx=['ding'])),
L("Funny thing. Every lamp leans toward the same house.",S('street',cam('wide',None,'left',d=14),[A('me',0,.8,'point','neutral',ry=0)],[O('lamp',-3,-2.2,scale=1.3,rz=[0,-8]),O('lamp',3,-2.2,scale=1.3,rz=[0,8]),EH()],time='sunset')),
L("The empty house at the end of the street. Nobody goes there.",S('street',cam('far',None,'push',d=16),[A('me',0,1.5,'idle','neutral',ry=0)],[EH(),O('lamp',-2.6,-1.6,scale=1.3),O('lamp',2.6,-1.6,scale=1.3)],time='night',vignette=.4,sfx=[['riser',.2]])),
L("Last night I was tired. I went inside without a word.",S('street',cam('mid',0),[A('me',0,.2,'walk','sleepy',ry=90,x=[-.8,1.6])],[O('lamp',-2.2,-1.2,scale=1.4)],time='night',sfx=['whoosh'])),
L("Behind me, my lamp sighed. Then it flickered out.",S('street',cam('low',None,'pull'),[A('me',1.6,.8,'idle','shock',ry=160)],[O('lamp',-1.2,-.8,scale=1.6)],time='night',vignette=.6,sfx=['thud',['riser',.3]]),post=.3),
L("The lamps weren't lights. They were a fence.",S('street',cam('wide',None,'pull',d=15),[A('me',0,1.3,'scared','shock',ry=180)],[O('lamp',-3,-2.2,scale=1.3,rz=[0,-8]),O('lamp',3,-2.2,scale=1.3,rz=[0,8]),EH()],time='night',flash=1,sfx=['boom'],big=dict(text='A FENCE!',color='#ff5a3c'))),
L("Goodnight is the password. It keeps them awake. And on guard.",S('street',cam('mid',0),[A('me',0,.3,'idle','shock')],[O('lamp',1.6,-1.2,scale=1.4)],time='night',vignette=.5),post=.5),
L("The door of the empty house creaked all the way open.",S('street',cam('far',None,'push',d=14),[A('me',0,1.4,'scared','scared',ry=180)],[EH(),O('door',0,-8.2,glow=1)],time='night',vignette=.6,shake=.15,sfx=['boom',['riser',.2]])),
L("A tall man in a top hat stepped into the dark.",S('street',cam('mid',0,'zoom'),[A('tall',0,-.2,'idle','evil',scale=1.3)],time='night',vignette=.6,sfx=['heartbeat']),post=.3),
L("He tipped his hat. He whispered my name.",S('street',cam('close',0),[A('tall',0,0,'wave','smug')],time='night',vignette=.6,sfx=['pop']),post=.4),
L("I ran. All the way to Grandma's house.",S('street',cam('wide',None,'left'),[A('me',-1.6,0,'run','scared',ry=90,x=[-2.2,2.2])],[O('lamp',0,-2.6,scale=1.3)],time='night',vignette=.5,sfx=['whoosh'])),
L("She was already on the porch, in her slippers.",S('kitchen',cam('mid',None),[A('grandma',-1.2,0,'wave','neutral',ry=50),A('me',1.3,.2,'idle','scared',ry=-50)],time='inside',sfx=['pop'])),
L("She looked at my dead lamp. And calmly said, goodnight.",S('street',cam('mid',None),[A('grandma',-1.2,0,'wave','love',ry=50)],[O('lamp',1.3,-.4,scale=1.4)],time='night',fx='sparkle',sfx=['sparkle',['ding',.6]])),
L("The lamp lit up again. Slowly. The man stopped at the edge of the light.",S('street',cam('wide',None,'pull'),[A('tall',-1.9,-1.8,'idle','sad',scale=1.2),A('me',1.2,.4,'idle','shock'),A('grandma',-.2,.4,'idle','neutral')],[O('lamp',.8,-1.6,scale=1.4)],time='night',vignette=.5,fx='sparkle',sfx=['sparkle'])),
L("Grandma whispered, he's only polite when somebody forgets.",S('street',cam('close',0),[A('grandma',0,0,'idle','neutral')],time='night',vignette=.5),post=.3),
L("Then he turned to me. And said, goodnight.",S('street',cam('face',0,'zoom'),[A('tall',0,0,'idle','evil',scale=1.2)],time='night',vignette=.65,sfx=['heartbeat']),post=.5),
L("Would you say it back, or run? Comment A or B!",S('street',cam('mid',0),[A('me',0,.4,'freeze','scared')],[O('lamp',1.5,-1.4,scale=1.4)],time='night',vignette=.5,big=dict(text="Like if you'd say it!",color='#ffd23f',size=100,y=330))),
])
# ================= C: compliments become cakes (silly, sweet twist)
me=dict(shirt='#e76f51',logo='C',hair='short',hairColor='#1c1c1c',skin='light',glasses=1,pants='#3a3f55',shoes='#ffffff')
grum=dict(shirt='#6b6f7a',pants='#4a4e59',hair='bald',skin='light',stache='#8a8f9c',belly=1,shoes='#222222',voice=V('am_onyx',.85,.95))
cast=vo({**folk,'me':me,'grum':grum,'dog':dict(kind='dog')})
CK=lambda x,z,s=.6: O('cake',x,z,scale=s)
mk('c',dict(title="In This Town, Every Compliment Turns Into A Cake 🍰 #shorts",topic="Every compliment about you makes a cake appear on your porch; grumpy neighbor secretly whispers compliments about me to his dog every night; I compliment him out loud and he gets his first cake",mood='silly',twist=11,music_changes=[[6,'chase'],[11,'sweet'],[19,'silly']],silence=[10],
 description="In this town, every compliment turns into a cake on your porch. Someone leaves me one every morning. I finally found out who. Would you share the cakes, or hide them?"+END,
 tags=TAGS_F,caption="Someone leaves a cake on my porch every morning. I found out who. 🍰 Would you SHARE the cakes or HIDE them? Comment A or B!"+HT+" #funny",cast=cast),[
L("Someone leaves a cake on my porch every single morning.",S('street',cam('wide',None,'push'),[A('me',-1.2,.8,'hold','shock',ry=30,hold=dict(o='cake',scale=.5,y=.95,z=1.1))],[O('house',2.4,-3.4),CK(1.6,-1.2,.5)],time='day',sfx=['pop','ding'])),
L("In this town, every compliment turns into a cake.",S('street',cam('wide',None),[A('girl',-1.7,0,'wave','happy',ry=40),A('baker',1.7,0,'cheer','happy',ry=-40)],time='day',sfx=[['ding',.3]])),
L("Say something nice about someone. A cake pops onto their porch.",S('street',cam('mid',None),[A('teacher',-1.3,0,'point','happy',ry=60),A('girl',1.3,0,'idle','love',ry=-60)],[CK(2.6,-1.8)],time='day',fx='sparkle',sfx=['sparkle','pop'])),
L("The girl next door? Forty cakes. She's very sparkly.",S('street',cam('wide',None,'left'),[A('girl',0,.2,'cheer','laugh')],[CK(-2.4,-1.5),CK(-1.4,-2.3),CK(1.6,-1.2),CK(2.6,-2),CK(-3,-2.8)],time='day',fx='confetti',sfx=['cheer'])),
L("The baker? Sixty. Her porch is basically a shop.",S('street',cam('wide',None),[A('baker',0,.2,'idle','happy')],[CK(-2.4,-1.5,.7),CK(-1.2,-2.3,.7),CK(1.6,-1.2,.7),CK(2.6,-2,.7),O('shop',0,-4.6,text='CAKES')],time='day',sfx=['pop','pop'])),
L("But Mr. Grumble next door? Zero. Ever.",S('street',cam('mid',None),[A('grum',0,.2,'idle','angry')],[O('house',2.8,-3.6)],time='day',sfx=[['wah',.4]])),
L("He scowls at the mailbox. He scowls at his own dog.",S('street',cam('mid',None),[A('grum',-1,0,'point','angry',ry=60),A('dog',1.3,.3,'sit','sad',ry=-60)],[O('mailbox',2.6,-.6)],time='day',sfx=['pop'])),
L("Every night he mumbles something to that dog, through the window.",S('room',cam('mid',None),[A('grum',-1,0,'idle','neutral',ry=50),A('dog',1.2,.3,'sit','happy',ry=-50)],time='night',vignette=.4,sfx=[['pop',.3]])),
L("I'm ten. I'm pretty normal. I get one cake a day.",S('room',cam('mid',0),[A('me',0,.2,'idle','neutral')],[CK(1.9,-1.2,.6)],time='inside',sfx=['pop'])),
L("Always a small strawberry one. Always at sunrise. Always just one.",S('street',cam('close',0),[A('me',0,0,'hold','happy',hold=dict(o='cake',scale=.55,y=.95,z=1.1))],time='day',sfx=['ding'])),
L("So I stayed up all night and listened at his window.",S('street',cam('mid',None,'push'),[A('me',-1,.2,'creep','neutral',ry=60),A('grum',1.6,-1.2,'idle','neutral',ry=-50)],[O('house',2.6,-3.6)],time='night',vignette=.5,sfx=[['riser',.2]]),post=.2),
L("Mr. Grumble whispered to his dog. About me.",S('room',cam('mid',None),[A('grum',-1,0,'idle','neutral',ry=50),A('dog',1.2,.3,'sit','happy',ry=-50)],time='night',vignette=.4,flash=1,sfx=['ding'],big=dict(text='ABOUT ME!',color='#ffd23f'))),
L("He said, that kid waved again. Good kid. Brave kid.",S('room',cam('close',0),[A('grum',0,0,'idle','love')],time='night',fx='hearts',fxat=[0,2,0],sfx=['sparkle']),who='grum'),
L("One kind whisper. One cake. Every single day.",S('street',cam('wide',None,'pull'),[A('me',-1,.4,'idle','shock',ry=40)],[CK(1.4,-.6,.7),O('house',2.6,-3.6)],time='sunset',sfx=['pop'])),
L("And nobody had ever said one nice word about him.",S('street',cam('mid',0),[A('grum',0,0,'idle','sad')],[O('house',2.8,-3.8)],time='sunset',vignette=.35,sfx=[['wah',.5]])),
L("So I yelled it across the street. Mr. Grumble is the nicest neighbor!",S('street',cam('wide',None,'pull'),[A('me',-1.5,.6,'cheer','laugh',ry=40),A('grum',1.7,-.8,'idle','shock',ry=-40)],time='sunset',sfx=['pop'])),
L("Sparkles. A huge chocolate cake landed on his porch. His first ever.",S('street',cam('mid',None),[A('grum',-1,0,'idle','shock',ry=50)],[CK(1.3,-.2,1)],time='sunset',fx='sparkle',sfx=['sparkle','ding'])),
L("His mustache wobbled. His dog ate the frosting.",S('street',cam('close',0),[A('grum',0,0,'cry','happy')],time='sunset',fx='hearts',fxat=[0,2,0],sfx=['pop'])),
L("He whispered, thank you, kid. Then whispered one more thing to the dog.",S('street',cam('mid',None),[A('grum',-1,0,'idle','love',ry=50),A('dog',1.2,.3,'sit','laugh',ry=-50)],time='sunset',sfx=['pop']),post=.3),
L("Forty cakes crashed onto my porch. The roof cracked.",S('street',cam('wide',None,'pull'),[A('me',0,1.2,'handsup','shock')],[O('house',-2.4,-3.6),CK(-2,-2,.8),CK(-1,-2.6,.8),CK(0,-2,.8),CK(1,-2.6,.8),CK(2,-2,.8)],time='sunset',shake=.4,shakedecay=1,fx='confetti',sfx=['boom','cheer'])),
L("Would you share the cakes, or hide them? Comment A or B!",S('street',cam('mid',0),[A('me',0,.3,'point','smug')],[CK(1.8,-1.2,.8),CK(-1.8,-1.2,.8)],time='sunset',sfx=['pop'],big=dict(text="Like if you'd share!",color='#ffd23f',size=100,y=330))),
])
