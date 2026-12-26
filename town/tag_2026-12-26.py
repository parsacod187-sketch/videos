"""Stories vom 2026-12-26 (A: Versprechen = Steine, B: dreizehnter Glockenschlag = Versteckspiel, C: Geschenke doppelt zurueck)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
D='2026-12-26'
TAGS_F=['shorts','inthistown','in this town','story','storytime','funny story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
TAGS_S=['shorts','inthistown','in this town','story','storytime','scary story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
def mk(slug,meta,lines):
    lines[0],lines[1]=lines[1],lines[0]   # JEDES Video beginnt mit 'In this town, ...'
    if slug=='b':
        lines[0]['say']="In this town, the clock strikes thirteen once a year. Everybody hides indoors."
        lines[2]['say']="Lights off. Nobody ever looks outside."
    save(f'{D}_town_{slug}',meta,lines)
def pile(n,spread=2.2,seed=1,z0=.2,sc=(.9,1.5)):
    import random; r=random.Random(seed); out=[]
    for i in range(n):
        out.append(O('rock',(r.random()-.5)*spread*2,z0+r.random()*1.4,y=r.random()*2.4*(i/n+.2),scale=sc[0]+r.random()*(sc[1]-sc[0]),color=r.choice(['#8a909c','#757b88','#9aa0ac'])))
    return out
# ================= A: Promises are rocks (silly)
me=dict(shirt='#e8453c',logo='K',hair='short',hairColor='#2a1c18',hat='cap',skin='brown',pants='#2f4f8f',shoes='#ffffff')
cast={**folk,'me':me,'plumber':dict(shirt='#d8433c',apron='#2f6fd6',hat='helmet',stache='#5a3a22',skin='light',pants='#2f6fd6',belly=1),
 'bully':{**folk['bully'],'voice':dict(voice='am_michael',pitch=1.05,speed=1.1)},'grandma':{**folk['grandma'],'voice':dict(voice='af_bella',pitch=.92,speed=.98)},
 'baker':{**folk['baker'],'voice':dict(voice='af_sky',pitch=1.0,speed=1.05)},'teacher':{**folk['teacher'],'voice':dict(voice='af_heart',pitch=1.0,speed=1.05)}}
mk('a',dict(title="In This Town, Every Promise Turns Into A Rock 🪨 #shorts",topic="Every promise becomes a rock you carry until you keep it; the bully escapes by promising to break every promise (paradox)",mood='silly',twist=17,music_changes=[[14,'chase'],[20,'sweet'],[23,'spooky']],silence=[22],
 description="In this town, every promise turns into a rock you must carry until you keep it. I made forty. Then I learned the bully's secret. Would you have said maybe?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_F,caption="I promised everyone everything. Now I'm under forty rocks. 🪨 Would YOU say maybe? #inthistown #story #storytime #plottwist #funny #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("I promised everyone in town everything. Now I'm buried under forty rocks.",S('street',cam('mid',0,'push'),[A('me',0,1.2,'strain','scared')],pile(14,2.8,3,z0=-1.6),sfx=['thud'])),
L("In this town, every promise turns into a rock. You carry it until you keep it.",S('street',cam('full',None),[A('baker',-1.3,0,'hold','happy',ry=40,hold=dict(o='rock',scale=.45,y=.9)),A('girl',1.3,0,'hold','happy',ry=-40,hold=dict(o='rock',scale=.8,y=.95))],sfx=[['pop',.5]])),
L("Say, I'll be right back, and you carry a pebble.",S('street',cam('mid',0),[A('baker',0,0,'wave','happy',hold=dict(o='rock',scale=.35,y=.95))],sfx=['pop'])),
L("Say, I'll love you forever, and you carry a boulder.",S('park',cam('mid',None),[A('runner',-.8,0,'strain','love',ry=50,hold=dict(o='rock',scale=1.7,y=1.2)),A('girl',1.2,0,'wave','love',ry=-50)],fx='hearts',fxat=[0,2,0],sfx=['thud'])),
L("That's why nobody here says see you later. They just say, bye, probably.",S('street',cam('wide',None,'left'),[A('teacher',-2,0,'walk','happy',ry=90,x=[-2.6,-1.4]),A('grandma',0,-.8,'wave','happy'),A('bully',2,.2,'walk','smug',ry=-90,x=[2.8,1.6])])),
L("Mr. Pipes the plumber said he'd fix a sink tomorrow, back in 1998.",S('street',cam('mid',0),[A('plumber',0,0,'point','happy')],sfx=[['ding',.3]])),
L("His rock is now a mountain. He lives on top.",S('park',cam('far',None,'rise',d=15,rise=3),[A('plumber',0,-6,'sit','sad',y=8.2)],[O('rock',0,-6,scale=9,color='#8a909c')],sfx=['boom'])),
L("Me? I'm eleven. I had never promised anything.",S('street',cam('mid',0),[A('me',0,0,'idle','smug')])),
L("Then I got the lead in the school play.",S('school',cam('mid',0,'zoom'),[A('me',0,.4,'cheer','laugh')],fx='confetti',sfx=['cheer'])),
L("Suddenly, everybody wanted a promise from me.",S('school',cam('wide',None,'push'),[A('me',0,1,'idle','scared',ry=0),A('baker',-2.2,-.6,'point','happy',ry=40),A('teacher',-.8,-1.2,'point','neutral',ry=15),A('bully',.9,-1.2,'point','smug',ry=-15),A('grandma',2.3,-.4,'point','happy',ry=-40)])),
L("Promise you'll share your lunch!",S('school',cam('close',0),[A('bully',0,0,'point','smug')]),who='bully'),
L("Promise you'll do your homework!",S('class',cam('mid',0),[A('teacher',0,-1,'point','angry')]),who='teacher'),
L("Promise you'll come to my party. At noon.",S('street',cam('mid',0),[A('baker',0,0,'wave','happy')]),who='baker'),
L("Promise you'll come to mine. Also at noon, dear.",S('park',cam('mid',0),[A('grandma',0,0,'hold','love',hold=dict(o='cake',scale=.6,y=.95,z=1.1))]),who='grandma'),
L("I said yes to all of them. I'm very polite.",S('street',cam('full',0,'pull'),[A('me',0,1.2,'strain','happy')],pile(8,2.6,5,z0=-1.4),sfx=[['thud',.3],['thud',.8]])),
L("By Saturday, I had forty rocks, and two parties at the same time.",S('street',cam('wide',0,'pull',d=11),[A('me',0,1.2,'strain','cry')],pile(30,3.4,7,z0=-2.2),sfx=['thud'],shake=.5)),
L("I couldn't keep a single promise. I couldn't even stand up.",S('street',cam('mid',0,'zoom'),[A('me',0,1.2,'sit','cry',y=.0)],pile(18,2.8,9,z0=-2,sc=(1,1.6)),sfx=[['wah',.5]])),
L("Then I noticed the bully, skipping past. Not carrying one pebble.",S('street',cam('full',None,'left'),[A('bully',0,0,'dance','smug',x=[-2.4,2.4])],sfx=[['ding',.2]])),
L("His secret? Every morning he promises, I will break every promise I make today.",S('street',cam('mid',None),[A('bully',-1,0,'point','smug',ry=60),A('me',1.2,.8,'idle','shock',ry=-40)],pile(6,1.6,4,z0=-1.5),sfx=['sparkle'])),
L("If he keeps it, he broke the others. If he breaks it, he kept it.",S('street',cam('close',0),[A('bully',0,0,'idle','evil')]),S('street',cam('face',0),[A('me',0,0,'idle',['shock','happy'])])),
L("The rocks can't solve that. So I tried it.",S('street',cam('mid',0,'zoom'),[A('me',0,1.2,'pointup','evil')],pile(20,3,2,z0=-2),sfx=[['riser',.1]])),
L("I promise to break every promise I make today.",S('street',cam('face',0),[A('me',0,0,'idle','evil')]),pre=.1,post=.5),
L("The rocks froze. Then they all popped like bubbles.",S('street',cam('wide',0,'rise',rise=2,d=11),[A('me',0,1.2,'cheer','laugh')],pile(24,3.4,6,z0=-2),fx='confetti',sfx=['boom','pop','pop'],flash=1)),
L("Forty rocks, gone. I felt light as a balloon.",S('street',cam('mid',0),[A('me',0,.6,'float','laugh',y=[0,1.6])],[O('balloon',1.6,.4,y=3),O('balloon',-1.6,.2,y=3.4,color='#4aa3ff')],fx='sparkle',sfx=['sparkle'])),
L("Then Grandma asked for one tiny promise. Visit me tomorrow?",S('park',cam('mid',None),[A('grandma',-1.1,0,'idle','love',ry=60),A('me',1.2,.2,'idle','happy',ry=-60)]),who='me'),
L("I said, maybe. Turns out maybe is the heaviest word of all.",S('sky',cam('far',None,'rise',d=14,rise=3),[A('me',0,0,'scared','scared',ry=0)],[O('rock',0,-3,y=9,scale=10,color='#8a909c')],vignette=.45,sfx=['boom',['riser',.2]]),post=.6),
])
# ================= B: Thirteenth bell = hide and seek (spooky)
me=dict(shirt='#6a4cd9',logo='M',hair='sides',hairColor='#e0a040',skin='light',pants='#2c3550',shoes='#ff7b3d')
cast={**folk,'me':me,'dog':dict(kind='dog'),'giant':dict(shirt='#ff7bb5',hair='pigtails',hairColor='#7a4a22',lash=1,skin='tan',pants='#4a6fe0',voice=dict(voice='af_sky',pitch=.85,speed=.9)),
 'grandma':{**folk['grandma'],'voice':dict(voice='af_bella',pitch=.92,speed=.98)},'teacher':{**folk['teacher'],'voice':dict(voice='af_heart',pitch=1.0,speed=1.05)}}
def walkers(): return [O('house',-7,-6,x=[-7,-2],color='#ffb35c'),O('house',6,-7,x=[6,2],color='#8fdc7a',roof='#3f5fa8'),O('lamp',-3,-1,x=[-3,0]),O('mailbox',3,0,x=[3,1.2]),O('bench',0,-3,x=[0,-2])]
mk('b',dict(title="In This Town, The Clock Strikes Thirteen 🔔 #shorts",topic="Clock strikes 13 once a year; the town sneaks away because a giant girl is counting for hide and seek",mood='spooky',twist=16,music_changes=[[8,'silly'],[10,'spooky'],[21,'chase']],silence=[12,13],
 description="In this town, the clock strikes thirteen once a year, and every house ends up somewhere new. This year I stayed awake. What would you do if she found you?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_S,caption="The whole town was tiptoeing. All except my house. 🔔 Would YOU have peeked? #inthistown #story #storytime #plottwist #scarystory #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("Last night I peeked during the thirteenth bell. And my whole town was sneaking away.",S('street',cam('mid',0,'push'),[A('me',0,.6,'creep','shock',ry=160,look=[0,-.2])],walkers(),time='night',vignette=.4,sfx=[['riser',.2]])),
L("In this town, the clock strikes thirteen once a year.",S('street',cam('low',None,'push',y=1),[],[O('clock',0,-6,y=7.5,scale=1.8)],time='night',sfx=['ding','ding'])),
L("Everybody hides indoors with the lights off. Nobody looks outside.",S('street',cam('wide',None,'left'),[A('teacher',-2.4,.2,'run','scared',ry=90,x=[-3.4,-1.8]),A('baker',2.3,.2,'run','scared',ry=-90,x=[3.4,1.8])],time='sunset')),
L("Nobody remembers why. It's tradition, like pie.",S('kitchen',cam('mid',None),[A('mom',-1.1,0,'hold','happy',ry=50,hold=dict(o='food',scale=.8)),A('me',1.2,0,'eat','happy',ry=-50)])),
L("But here's the weird part. Every year, the town ends up somewhere new.",S('street',cam('far',None,'right',d=14),[],[O('shop',-4,-3,text='BANK'),O('house',3,-4)],time='day')),
L("Last year, the bank was next to the park. This year, it's next to my school.",S('park',cam('wide',None),[],[O('shop',0,-8,text='BANK')]),S('school',cam('wide',None),[],[O('shop',-8,-6,text='BANK')])),
L("Grandma says it's feng shui.",S('park',cam('mid',0),[A('grandma',0,0,'wave','smug')]),who='grandma'),
L("My teacher says it's a very strong wind.",S('class',cam('mid',0),[A('teacher',0,-1,'point','neutral')]),who='teacher'),
L("I'm eleven. I do not believe in wind that strong.",S('street',cam('face',0,'zoom'),[A('me',0,0,'idle',['neutral','angry'])],time='day')),
L("So this year, I pretended to sleep. With one eye open.",S('room',cam('mid',0),[A('me',0,-.2,'sit','sleepy',y=.75)],[O('bed',0,.4)],time='night',vignette=.35,sfx=['tick'])),
L("One. Two. Three. The bell echoed through the dark.",S('street',cam('low',None,'push',y=1),[],[O('clock',0,-6,y=7.5,scale=1.8)],time='night',sfx=['ding',['ding',.8],['ding',1.6]],vignette=.4)),
L("Ten. Eleven. Twelve. Then I heard footsteps. Thousands of them.",S('room',cam('close',0),[A('me',0,-.2,'sit','scared',y=.75)],[O('bed',0,.4)],time='night',vignette=.55,sfx=['heartbeat',['heartbeat',.7],['tick',1.2]]),post=.2),
L("Thirteen.",S('street',cam('far',None,'push',d=16),[],[O('clock',0,-6,y=7.5,scale=1.8)],time='night',sfx=['boom'],flash=1,vignette=.4),pre=.1,post=.8),
L("I looked out my window. Every house was walking.",S('street',cam('wide',None,'left',d=12),[],walkers(),time='night',vignette=.35,sfx=[['riser',.2]])),
L("On tiptoe. The lamps, the benches, even the mailbox.",S('street',cam('mid',None),[A('dog',-1.3,.6,'creep','scared',ry=60,x=[-1.8,-.4])],[O('lamp',-.2,-1,x=[-.2,1.8]),O('mailbox',1.6,.2,x=[1.6,3.2]),O('bench',.2,-2.4,x=[.2,2.6])],time='night',vignette=.4)),
L("They were all sneaking away from the hill.",S('street',cam('wide',None,'right',d=13),[],[O('house',2,-7,x=[2,-3]),O('house',-6,-7,x=[-6,-9]),O('tree',5,-4,x=[5,2.5])],time='night')),
L("Because behind it stood a giant girl, with her eyes shut tight.",S('park',cam('far',None,'rise',d=17,y=1.2,rise=2),[A('giant',0,-10,'idle','sleepy',scale=4.2,y=-4.5)],time='night',vignette=.45,sfx=[['boom',.3]])),
L("She was counting. The bell was her voice.",S('park',cam('far',None,'push',d=15,y=2),[A('giant',0,-10,'idle',['sleepy','sleepy'],scale=4.2,y=-4.5)],time='night',sfx=['ding'],vignette=.5)),
L("Hide and seek. My town has been hiding for hundreds of years.",S('street',cam('high',None,'pull',d=14),[],walkers(),time='night',sfx=['sparkle'])),
L("Houses only move when everybody inside is asleep. I was awake.",S('room',cam('mid',0,'zoom'),[A('me',0,-.2,'sit','scared',y=.75)],[O('bed',0,.4)],time='night',vignette=.5,sfx=['heartbeat'])),
L("So my house stayed. All alone, on an empty street.",S('street',cam('far',None,'pull',d=16),[],[O('house',0,-4,color='#6a4cd9',roof='#c4483c')],time='night',vignette=.5)),
L("The giant opened her eyes. Right at my window.",S('park',cam('far',None,'push',d=16,y=2),[A('giant',0,-10,'idle',['neutral','happy'],scale=4.2,y=-4.5)],time='night',sfx=['boom'],vignette=.5)),
L("Found you.",S('street',cam('face',0,'zoom'),[A('giant',0,0,'idle','evil',scale=1)],time='night',vignette=.6),who='giant',pre=.15,post=.45),
L("Now it's your turn to hide. I'll count to thirteen.",S('park',cam('far',None,'rise',d=17,y=1.5,rise=3),[A('giant',0,-10,'idle',['happy','sleepy'],scale=4.2,y=-4.5),A('me',0,2,'run','scared',ry=180,z=[2,-1])],time='night',vignette=.45,sfx=[['ding',.4]]),who='giant',post=.6),
])
# ================= C: Gifts must be returned doubled (silly)
me=dict(shirt='#27c46a',logo='S',hair='bun',hairColor='#3a2a20',lash=1,skin='dark',pants='#7b5cff',shoes='#ffd93d')
cast={**folk,'me':me,'bully':{**folk['bully'],'voice':dict(voice='am_michael',pitch=1.05,speed=1.1)},'grandma':{**folk['grandma'],'voice':dict(voice='af_bella',pitch=.92,speed=.98)},
 'baker':{**folk['baker'],'voice':dict(voice='af_sky',pitch=1.0,speed=1.05)},'teacher':{**folk['teacher'],'voice':dict(voice='af_heart',pitch=1.0,speed=1.05)},
 'mailman':dict(shirt='#2f56b0',hat='cap',stache='#3a2a20',skin='tan',pants='#1d2c55',shoes='#111')}
def socks(n,seed=1,spread=3.2,ymax=0):
    import random; r=random.Random(seed); return [O('slippers',(r.random()-.5)*spread*2,r.random()*3-.5,y=r.random()*ymax,scale=.8+r.random()*.8,ry=r.randint(0,180)) for _ in range(n)]
mk('c',dict(title="In This Town, Every Gift Must Be Returned Double 🧦 #shorts",topic="Gifts must be returned doubled by midnight; chain explodes into socks; kid gives 'nothing', double nothing is nothing; grandma's other sock",mood='silly',twist=22,music_changes=[[12,'chase'],[19,'sweet'],[22,'spooky']],silence=[21],
 description="In this town, every gift must be returned doubled by midnight. One smelly sock almost buried us all. Would you have thought of giving nothing?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_F,caption="One smelly sock. Ten thousand socks owed. 🧦 Would YOU give nothing? #inthistown #story #storytime #plottwist #funny #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("Someone gave me one smelly sock. Now I owe the whole town ten thousand.",S('street',cam('wide',0,'pull',d=11),[A('me',0,.8,'scared','shock')],socks(40,3,4,1.5),sfx=[['thud',.4]],shake=.4)),
L("In this town, every gift must be returned doubled by midnight. No refunds.",S('street',cam('full',None),[A('baker',-1.3,0,'hold','happy',ry=50,hold=dict(o='gift',scale=.7)),A('girl',1.3,0,'hold','shock',ry=-50)],sfx=['sparkle'])),
L("Get one cookie in the morning, and you owe two cookies by night.",S('street',cam('mid',None),[A('baker',-1,0,'hold','happy',ry=60,hold=dict(o='food',scale=.7,y=1.1)),A('runner',1.1,0,'idle','shock',ry=-60)],sfx=[['ding',.5]]),S('kitchen',cam('mid',0),[A('runner',0,-.3,'eat','sad')],[O('table',0,1),O('food',-.8,1,y=1.45),O('food',.8,1,y=1.45)],w=.8)),
L("That's why everyone here is generous. And exhausted.",S('street',cam('wide',None,'right'),[A('teacher',-2,0,'walk','sleepy',ry=90,x=[-2.6,-1.4]),A('mailman',.3,-.8,'walk','sleepy',ry=90,x=[-.2,.8]),A('girl',2.2,.2,'walk','sad',ry=90,x=[1.8,3])])),
L("The mailman got one postcard in 2011. He's still returning postcards.",S('street',cam('mid',0),[A('mailman',0,0,'strain','cry',hold=dict(o='gift',scale=.75,y=.95,z=1.1))],[O('mailbox',1.8,.2),O('mailbox',2.8,-.4)],sfx=[['wah',.7]])),
L("A gift isn't a present here. It's a bill with a bow on it.",S('street',cam('close',0),[A('me',0,.6,'hold','smug',hold=dict(o='gift',scale=.7,y=.95))],sfx=['ding'])),
L("So I never accept presents. I even hide on my birthday.",S('room',cam('mid',0),[A('me',0,-.2,'hide' if False else 'scared','scared',y=0)],[O('bed',2,.2),O('gift',-1.5,.8),O('gift',-2.4,.2,color='#ff5a7a')])),
L("Last Tuesday, something fell into my arms. A green sock.",S('street',cam('mid',0,'push'),[A('me',-.4,.4,'hold','shock',hold=dict(o='slippers',scale=.8,y=.8,z=1.1)),A('grandma',2.6,-4.5,'wave','happy',scale=.9)],[O('lamp',2.2,-1)],sfx=[['thud',.2]])),
L("It smelled like onions and sadness. It was a gift, so I owed two.",S('street',cam('face',0,'zoom'),[A('me',0,0,'idle',['shock','sad'])],sfx=[['wah',.6]])),
L("Two socks to the bully. He owed four. The baker owed eight.",S('school',cam('mid',None),[A('me',-1.1,0,'hold','smug',ry=60,hold=dict(o='slippers',scale=.8,y=.8,z=1.1)),A('bully',1.2,0,'hold','shock',ry=-60,hold=dict(o='slippers',scale=.8,y=.8,z=1.1))],socks(4,2,2.4,.5),sfx=['pop'])),
L("Then sixteen. Then thirty-two. Then sixty-four.",S('street',cam('wide',None,'push'),[A('baker',-2.2,0,'run','scared',ry=40),A('teacher',0,-1.2,'run','scared',ry=-40),A('girl',2.2,.4,'run','shock',ry=-60)],socks(20,5,3.6,.5),sfx=['whoosh','pop'])),
L("By Friday, socks were flying out of every window.",S('street',cam('high',None,'pull',d=13),[],[O('house',-5,-5),O('house',5,-5),*socks(30,8,4.5,3)],fx='confetti',sfx=['whoosh','pop','pop'])),
L("Everyone owed everyone. The whole town was drowning in socks.",S('street',cam('wide',None,'rise',rise=3,d=12),[A('teacher',-2.4,0,'scared','scared'),A('mailman',0,-1.2,'scared','cry'),A('baker',2.4,.2,'handsup','shock')],socks(60,4,5,3),sfx=['riser'],shake=.5)),
L("I had one idea. A terrible, brilliant idea.",S('street',cam('face',0,'zoom'),[A('me',0,0,'idle','evil')],vignette=.4),post=.3),
L("I walked up to the bully. And I gave him nothing.",S('school',cam('mid',None),[A('me',-1,0,'point','smug',ry=70,x=[-2,-1]),A('bully',1.2,0,'idle','shock',ry=-60)],sfx=[['ding',1.2]])),
L("He had to return double. And double nothing is nothing.",S('school',cam('close',0),[A('bully',0,0,'idle',['shock','neutral'])],sfx=['tick']),post=.3),
L("He stared. Then he gave nothing to the baker. She gave nothing to the teacher.",S('street',cam('wide',None,'left'),[A('bully',-2.2,0,'point','shock',ry=70),A('baker',-.4,0,'point','neutral',ry=70),A('teacher',1.4,0,'point','shock',ry=-60)],socks(10,6,3,.4))),
L("The socks stopped. Then they all vanished, with a pop.",S('street',cam('wide',0,'rise',rise=2,d=12),[A('me',0,.6,'cheer','laugh')],socks(30,4,5,2),fx='smoke',sfx=['boom','pop','pop','pop'],flash=1)),
L("The whole town cheered. I felt like a genius.",S('street',cam('wide',None),[A('baker',-2.6,-1.2,'cheer','laugh'),A('girl',-1.3,.2,'dance','laugh'),A('me',0,.9,'cheer','smug'),A('teacher',1.3,-.6,'cheer','laugh'),A('bully',2.6,-1.2,'cheer','happy')],fx='confetti',sfx=['cheer'])),
L("Then Grandma hugged me and said she was so proud.",S('street',cam('mid',None),[A('me',-.85,.2,'hug','happy',ry=70),A('grandma',.95,0,'hug','love',ry=-70)],fx='hearts',fxat=[0,2,0],sfx=['sparkle'])),
L("She handed me a little wrapped box. I knitted it myself, sweetie.",S('street',cam('close',0),[A('grandma',0,0,'hold','love',hold=dict(o='gift',scale=.7,y=.95,z=1.1))],sfx=[['ding',.5]]),who='grandma'),
L("Inside was a green sock. The other one.",S('street',cam('face',0,'zoom'),[A('me',0,0,'idle',['happy','shock'])],vignette=.5,sfx=['heartbeat'])),
L("Her smiling in the window, last Tuesday. She'd been knitting.",S('street',cam('far',None,'pull',d=14),[A('grandma',2.6,-4.5,'wave','evil',scale=.9),A('me',-.6,.4,'hold','shock',hold=dict(o='slippers',scale=.8,y=.8,z=1.1))],vignette=.5,sfx=['boom'])),
L("I have until midnight to return two. Grandma knits fast.",S('street',cam('mid',None,'push'),[A('me',-.8,.2,'scared','scared',ry=40),A('grandma',1,0,'idle','smug',ry=-50)],[O('gift',.2,.8,color='#ff5a7a')],vignette=.5,sfx=[['tick',.2],['tick',.8]]),post=.6),
])
