"""Stories vom 2026-12-28 (A: 'cheese' regnet Kaese, Papagei auf dem Hut sagt es; B: um neun einfrieren, Statue = Postbote; C: groesster Hut Montag steuert Wetter, Hut = UFO)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
D='2026-12-28'
TAGS_F=['shorts','inthistown','in this town','story','storytime','funny story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
TAGS_S=['shorts','inthistown','in this town','story','storytime','scary story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
def mk(slug,meta,lines):
    lines[0],lines[1]=lines[1],lines[0]   # Regel-Zeile zuerst, Hook als Zeile 1
    save(f'{D}_town_{slug}',meta,lines)
V=lambda v,p=1.0,s=1.0: dict(voice=v,pitch=p,speed=s)
def vo(c):
    return {**c,'bully':{**c['bully'],'voice':V('am_michael',1.05,1.1)},'grandma':{**c['grandma'],'voice':V('af_bella',.92,.98)},'baker':{**c['baker'],'voice':V('af_sky',1.0,1.05)},'teacher':{**c['teacher'],'voice':V('af_heart',1.0,1.05)}}
CH=dict(o='food',scale=.6,y=1.0,z=1.1)
# ================= A: cheese rain (silly)
me=dict(shirt='#2ec4b6',logo='P',hair='bun',hairColor='#2a1c18',lash=1,skin='light',pants='#ff6b6b',shoes='#ffffff')
cast=vo({**folk,'me':me,'zip':dict(shirt='#ffffff',pants='#2b2d42',hat='top',stache='#2a1c18',skin='tan',tie='#d62828',voice=V('am_michael',.95,1.0)),'pip':dict(kind='pigeon',voice=V('am_puck',1.7,1.15))})
mk('a',dict(title="In This Town, Never Say The C Word 🧀 #shorts",topic="Saying cheese makes it rain cheese; picture day photographer never says it; the bird on his hat does; pizza shop saves the day; Pip learns a bigger word",mood='silly',twist=16,music_changes=[[7,'chase'],[16,'silly'],[23,'spooky']],silence=[15],
 description="In this town, whenever anyone says the word cheese, it rains cheese. On picture day, my whole school got buried and everyone blamed me. Would you have found the real culprit?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_F,caption="Picture day buried my school in cheese. 🧀 Would YOU have guessed who said it? #inthistown #story #storytime #plottwist #funny #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("Picture day just buried my whole school in cheese. And everyone blames me.",S('class',cam('mid',None,'push'),[A('me',-1.2,.4,'handsup','shock',ry=40),A('teacher',1.3,0,'scared','shock',ry=-40)],[O('food',-2.2,-1.5,color='#ffd23f',scale=1.4),O('food',2.4,-1.2,color='#ffd23f',scale=1.2),O('food',0,-2,color='#ffd23f',scale=1.6)],fx='dust',sfx=['thud',['pop',.3]])),
L("In this town, whenever anyone says the word cheese, it rains cheese.",S('street',cam('wide',None),[A('baker',-1.7,0,'point','shock',ry=40),A('runner',1.7,0,'handsup','scared',ry=-40)],[O('food',-.2,-1.5,color='#ffd23f',scale=1.2)],sfx=[['ding',.3],['thud',.9]])),
L("Real cheese. Hard, yellow, and falling fast. Last week it knocked out a mailbox.",S('street',cam('mid',None),[A('grandma',-1,0,'scared','shock',ry=40)],[O('mailbox',1.6,-.4,rz=40),O('food',1.4,.6,color='#ffd23f',scale=.8)],time='day',sfx=['thud'])),
L("So nobody says it. Not even at the pizza shop. They call it, the C word.",S('street',cam('mid',0),[A('baker',0,0,'point','smug')],[O('shop',2.2,-3,text='PIZZA')],time='day'),who='baker'),
L("Cameras? Banned. Smiling for photos? Suspicious. Our family albums are all backs of heads.",S('room',cam('mid',0),[A('mom',0,0,'point','neutral')],[O('table',1.8,-1)],time='inside')),
L("I'm ten, and I love photos. So this is a tragedy.",S('room',cam('close',0),[A('me',0,0,'hold','sad',hold=dict(o='phone',scale=.5,y=1.0,z=1.1))],time='inside',sfx=[['wah',.5]])),
L("Then Mr. Zip came to school, the new photographer. With a tiny bird on his hat.",S('class',cam('wide',None),[A('zip',0,0,'idle','happy'),A('pip',0,0,'idle','happy',y=2.4,scale=.5),A('teacher',-2,-.6,'idle','shock',ry=40)],sfx=['pop'])),
L("The teacher whispered, whatever you do, don't say it. He said, I would never.",S('class',cam('mid',None),[A('teacher',-1.2,0,'point','angry',ry=60),A('zip',1.3,0,'idle','smug',ry=-60),A('pip',1.3,0,'idle','happy',y=2.4,scale=.5)]),who='teacher'),
L("Smile on three. One. Two. Three. Click.",S('class',cam('wide',None,'push'),[A('me',-1.6,.8,'idle','happy'),A('girl',-.4,.8,'idle','happy'),A('bully',.9,.8,'idle','smug'),A('baker',2,.8,'idle','happy'),A('zip',0,-1.4,'point','smug',ry=180)],sfx=['tick','tick','ding'],flash=1)),
L("Silence. Everyone relaxed. And then a voice squeaked, cheese!",S('class',cam('mid',0),[A('me',0,.2,'idle','shock')],sfx=[['riser',.1]]),post=.4),
L("The ceiling opened. Cheese poured in. Wheels, wedges, slices, everything.",S('class',cam('wide',None,'pull'),[A('me',-1.6,.6,'handsup','scared'),A('girl',0,.6,'scared','scared'),A('bully',1.8,.6,'handsup','shock')],[O('food',-2.4,-2,color='#ffd23f',scale=1.5),O('food',2.3,-1.6,color='#ffd23f',scale=1.3),O('food',0,-2.6,color='#ffd23f',scale=2)],fx='dust',shake=.4,sfx=['thud','thud','boom'])),
L("Who said it?! Everybody looked at me. I was mid-yawn, with my mouth shaped like, ee.",S('class',cam('wide',0,'push'),[A('me',0,1.2,'idle','shock',ry=0),A('teacher',-2.3,-.4,'point','angry',ry=40),A('bully',2.3,-.4,'point','smug',ry=-40),A('girl',-.9,-1.2,'point','angry',ry=15)])),
L("The punishment is the cheese tax. Dig out the whole school before sunset. Alone.",S('class',cam('mid',0),[A('teacher',0,-1,'point','angry')],time='sunset'),who='teacher'),
L("We tried a second photo. One, two, three. Click. Squeak. Cheese! More cheese.",S('class',cam('mid',None),[A('me',-1,.2,'strain','scared',ry=40),A('zip',1.4,-.4,'point','smug',ry=-40),A('pip',1.4,-.4,'idle','happy',y=2.4,scale=.5)],[O('food',0,-1.8,color='#ffd23f',scale=1.6)],fx='dust',sfx=['thud',['pop',.2]])),
L("But the photographer never moved his lips. I was sure of it.",S('class',cam('face',None,'zoom'),[A('zip',0,0,'idle','smug'),A('pip',0,0,'idle','happy',y=2.4,scale=.5)])),
L("The squeak always came from above. From his hat.",S('class',cam('close',0,'rise',rise=1.5),[A('zip',0,0,'idle','neutral'),A('pip',0,0,'idle','smug',y=2.4,scale=.5)],sfx=[['riser',.1]])),
L("It was the bird. Pip is a parrot. Parrots repeat whatever they hear.",S('class',cam('close',1,'zoom'),[A('pip',0,0,'idle','laugh',scale=1.4,y=.7)],sfx=['sparkle','pop'],big=dict(text='PIP!',color='#ffd23f'))),
L("Pip loves the word cheese because everyone gasps when he says it.",S('class',cam('mid',0),[A('pip',0,0,'cheer','smug',scale=1.4,y=.7)],sfx=['pop'])),
L("So I made a deal. Pip could say it, but only at the pizza shop.",S('street',cam('mid',None),[A('me',-1.3,0,'point','smug',ry=50),A('pip',1.2,0,'idle','happy',scale=1.2,y=.5,ry=-50)],[O('shop',0,-4,text='PIZZA')],time='day')),
L("The baker opened a giant oven. Pip squeaked. Cheese rained straight onto the dough.",S('street',cam('wide',None),[A('baker',-1.4,0,'cheer','laugh',ry=30),A('pip',1.4,0,'cheer','smug',scale=1.2,y=.5,ry=-30)],[O('shop',0,-4,text='PIZZA'),O('food',0,-1.6,color='#ffd23f',scale=1.4)],fx='confetti',sfx=['pop','cheer'])),
L("The whole town had pizza night. Free. The cheese tax was paid in pizza.",S('park',cam('wide',None,'pull'),[A('me',-2,0,'eat','happy'),A('girl',-.7,0,'eat','happy'),A('bully',.7,0,'eat','happy'),A('teacher',2,0,'eat','smug')],[O('table',0,-1.6),O('food',0,-1.6,y=1.5,scale=1.4)],time='sunset',fx='hearts',fxat=[0,2,0])),
L("Mr. Zip said, my best photo ever. And it was. Nobody had a mouth full of cheese.",S('park',cam('mid',None),[A('zip',-1.2,0,'wave','laugh',ry=40),A('me',1.3,0,'cheer','happy',ry=-40)],time='sunset',sfx=['cheer'])),
L("Pip looked so proud. He said, cheese. Cheese. Cheese. Cheese.",S('park',cam('mid',0,'push'),[A('pip',0,0,'cheer','smug',scale=1.5,y=.6)],time='sunset',sfx=['pop','pop','pop'])),
L("Then he looked at the sky, took a deep breath, and learned a brand new word.",S('park',cam('far',None,'rise',d=15,rise=3),[A('pip',0,0,'idle','evil',scale=1.3,y=.6)],time='night',vignette=.45,sfx=[['riser',.1]]),post=.5),
L("It was much bigger than cheese. And the sky began to rumble.",S('street',cam('far',None,'pull',d=17,y=1.5),[A('me',0,.4,'scared','shock',ry=180)],time='storm',vignette=.5,shake=.3,sfx=['boom',['riser',.2]]),post=.6),
])
# ================= B: freeze at nine (spooky)
me=dict(shirt='#6a4cd9',logo='M',hair='spiky',hairColor='#8a4b2a',skin='dark',pants='#2b2d42',shoes='#ff9f1c',beanie=1)
stat=dict(skin='grey',shirt='#b9bec9',pants='#a5abb8',shoes='#a5abb8',hairColor='#9da3b0',hat='cap',voice=V('am_onyx',.85,.9))
cast=vo({**folk,'me':me,'stat':stat,'dog':dict(kind='dog')})
FZ=lambda n,x,z=0,face='frozen',ry=0: A(n,x,z,'freeze',face,ry=ry)
mk('b',dict(title="In This Town, Everyone Freezes At Nine ⏰ #shorts",topic="Everyone freezes for one minute at nine; moving adds a minute; the statue is the old mailman delivering forty years of mail; clock ticks backwards",mood='spooky',twist=16,music_changes=[[9,'spooky'],[14,'chase'],[16,'sweet'],[21,'spooky']],silence=[13,14],
 description="In this town, when the clock strikes nine, everyone must freeze for one whole minute. Last night I peeked, and the old statue started to walk. Would you have peeked?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_S,caption="At nine, the whole town froze. Except the statue. ⏰ Would YOU have peeked? #inthistown #story #storytime #plottwist #scarystory #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("Last night at nine o'clock, the whole town froze. Except me. And the old statue.",S('street',cam('wide',None,'push'),[FZ('baker',-2),FZ('runner',-.7),FZ('teacher',.8),A('stat',2.2,-.6,'walk','happy',ry=-60),A('me',0,1.3,'idle','shock',ry=0)],time='night',vignette=.45,sfx=[['riser',.2]])),
L("In this town, when the clock strikes nine, everyone must freeze for one whole minute.",S('street',cam('wide',None),[A('baker',-1.8,0,'point','scared',ry=40),A('teacher',1.8,0,'point','scared',ry=-40)],[O('clock',0,-4,y=3)],time='night',sfx=[['ding',.3]])),
L("Baker mid-pour. Runner mid-jump. Teacher mid-yell. Even the dogs freeze mid-scratch.",S('street',cam('wide',None,'left'),[FZ('baker',-2.2),A('runner',-.8,0,'jump','frozen',y=[.6,.6]),FZ('teacher',.6,0,'angry'),A('dog',2,0,'sit','frozen',ry=-40)],time='night')),
L("Nobody knows who made the rule. It's written on the town hall clock in tiny letters.",S('townhall',cam('mid',None),[A('grandma',-1.5,0,'point','neutral',ry=40)],[O('clock',1.4,-1.5,y=2,scale=1.3)],time='night')),
L("If anyone moves, the clock adds an extra minute. For everyone. So nobody moves.",S('street',cam('mid',None),[A('bully',-1,0,'sneeze','shock',ry=40),FZ('girl',1.2,0,'angry',-40)],time='night',sfx=['tick','tick'])),
L("I'm nine, and I giggle. Last month I cost the town six extra minutes.",S('street',cam('mid',0),[A('me',0,0,'laugh','laugh')],time='night',sfx=['ding'])),
L("Every night, I stand frozen, staring at the old statue in the square. Hands out, holding a box.",S('park',cam('mid',None),[A('me',-1.5,.8,'freeze','frozen',ry=40),A('stat',1.3,0,'hold','neutral',ry=-30,hold=dict(o='gift',scale=.7,y=.95,z=1.1))],time='night')),
L("He's been there forever. But lately, I think he's getting closer.",S('park',cam('close',1,'push'),[A('stat',0,0,'hold','neutral',hold=dict(o='gift',scale=.7,y=.95,z=1.1))],time='night',vignette=.4)),
L("Monday, he stood by the fountain. Tuesday, by the bench. Wednesday, by the bakery.",S('park',cam('mid',None),[A('stat',-1.8,0,'hold','neutral',ry=50,hold=dict(o='gift',scale=.7,y=.95,z=1.1))],[O('flower',1,-1)],time='night'),S('park',cam('mid',None),[A('stat',0,0,'hold','neutral',ry=50,hold=dict(o='gift',scale=.7,y=.95,z=1.1))],[O('bench',2,-1)],time='night'),S('street',cam('mid',None),[A('stat',1.8,0,'hold','neutral',ry=50,hold=dict(o='gift',scale=.7,y=.95,z=1.1))],[O('shop',-2,-3,text='BAKERY')],time='night')),
L("And every morning, someone finds a strange old letter at their door.",S('street',cam('mid',0),[A('grandma',0,0,'hold','shock',hold=dict(o='gift',scale=.5,y=.95,z=1.1))],[O('door',2,-2)],time='day',sfx=['pop'])),
L("Grandma got one on Tuesday. She cried happy tears and wouldn't say why.",S('park',cam('close',0),[A('grandma',0,0,'cry','love')],time='day',fx='hearts',fxat=[0,2,0],sfx=['sparkle'])),
L("Nobody connected it. Everyone is frozen when it happens. Except, maybe, me.",S('street',cam('mid',0),[A('me',0,0,'idle','neutral')],time='day')),
L("Last night, I peeked. One eye open. Like a very quiet spy.",S('street',cam('face',0,'zoom'),[A('me',0,0,'creep','scared',ry=170)],time='night',vignette=.55,sfx=['heartbeat'])),
L("Bong. Nine o'clock. Everyone froze. The street went silent. Then, click. Click. Click.",S('street',cam('wide',None),[FZ('baker',-2.2),FZ('teacher',-.9),FZ('runner',.5),A('stat',2.2,-.6,'walk','happy',ry=-80,x=[2.4,.4]),A('me',0,1.4,'freeze','scared',ry=170)],[O('clock',0,-5,y=3)],time='night',vignette=.5,sfx=['boom','tick','tick','tick'])),
L("The statue stepped off. His stone face cracked into a very shy smile.",S('park',cam('close',1,'push'),[A('stat',0,0,'wave','happy')],time='night',vignette=.4,sfx=['sparkle'])),
L("I almost screamed. But screaming is moving. So I just squeaked.",S('street',cam('face',0),[A('me',0,0,'freeze','scared')],time='night',vignette=.6,sfx=[['pop',.3]]),post=.3),
L("He wasn't a statue. He was the old mailman, and this was his only minute to deliver.",S('street',cam('mid',None),[A('stat',-1.2,0,'wave','happy',ry=50),A('me',1.4,.2,'idle','shock',ry=-50)],time='night',sfx=['ding'])),
L("Forty years of lost letters. One delivery per night. He was so far behind.",S('street',cam('wide',None),[A('stat',0,0,'walk','sad',x=[-1,1])],[O('gift',-2.2,-1),O('gift',-1.4,-1.5),O('gift',2.2,-1.2),O('gift',1.4,-1.6)],time='night')),
L("So I did the bravest thing. I giggled on purpose. Ha ha ha.",S('street',cam('mid',0,'push'),[A('me',0,0,'laugh','laugh')],time='night',sfx=['ding',['ding',.8]])),
L("Every giggle gave him another minute. We delivered nineteen letters. And the last one was for me.",S('street',cam('wide',None,'left'),[A('stat',-1.8,0,'run','happy',ry=90,x=[-2.6,1.6]),A('me',-.4,.6,'run','laugh',ry=90,x=[-1.4,2.2])],time='night',fx='sparkle',sfx=['whoosh'])),
L("It said, thank you for the extra minutes. Signed, the clock.",S('street',cam('close',0),[A('me',0,0,'hold','shock',hold=dict(o='gift',scale=.5,y=.95,z=1.1))],time='night',vignette=.4),post=.3),
L("The mailman tipped his hat. He whispered, who delivers the clock's mail?",S('street',cam('mid',None),[A('stat',-1.1,0,'wave','smug',ry=50),A('me',1.3,.2,'idle','shock',ry=-50)],time='night',sfx=['ding'])),
L("Then the town hall clock made a sound I'd never heard. It began to tick backwards.",S('townhall',cam('far',None,'push',d=15,y=1.5),[],[O('clock',0,-5,y=3.2,scale=2)],time='night',vignette=.5,shake=.2,sfx=['boom',['tick',.3],['tick',.7],['tick',1.1]]),post=.6),
])
# ================= C: biggest hat (chase)
me=dict(shirt='#ff5a7a',logo='K',hair='short',hairColor='#1a1a1a',skin='tan',pants='#4aa3ff',shoes='#ffffff',glasses=1)
mayor=dict(shirt='#7b2d26',pants='#2b2d42',hat='top',skin='light',tie='#ffd23f',belly=1,voice=V('am_fenrir',.9,.95))
cast=vo({**folk,'me':me,'mayor':mayor})
HAT=lambda n,x,z,h,s=1,**k: A(n,x,z,'idle','happy',**k)
mk('c',dict(title="In This Town, The Biggest Hat Controls The Weather 🎩 #shorts",topic="Monday's biggest hat controls the weather; the mayor's floating hat is a UFO; town stacks hats on narrator; aliens just wanted to say hi; a moon-sized hat arrives",mood='chase',twist=15,music_changes=[[7,'chase'],[15,'silly'],[20,'sweet'],[23,'spooky']],silence=[14],
 description="In this town, whoever wears the biggest hat on Monday controls the weather. The mayor's hat floats, hums, and has tiny lights. Would you have noticed?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_F,caption="The mayor's hat floats. And hums. 🎩 Would YOU have noticed? #inthistown #story #storytime #plottwist #funny #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("Right now it's snowing pancakes, and the whole town is sticky.",S('street',cam('wide',None,'pull'),[A('baker',-2,0,'eat','happy'),A('girl',-.4,0,'cheer','laugh'),A('runner',1.3,0,'eat','laugh')],time='day',fx='snow',sfx=['pop','cheer'])),
L("In this town, whoever wears the biggest hat on Monday controls the weather.",S('townhall',cam('wide',None),[A('mayor',0,0,'point','smug')],[O('ufo',0,-.5,y=3.4,scale=.8)],time='day',sfx=[['ding',.3]])),
L("Last Monday, Mrs. Pell wore a flower pot. It drizzled on her roses. So cute.",S('park',cam('mid',0),[A('grandma',0,0,'cheer','happy',hat='party')],[O('flower',1.8,-.6)],time='day',fx='rain',sfx=['sparkle'])),
L("The week before, the baker wore a cake. It rained sprinkles.",S('street',cam('mid',0),[A('baker',0,0,'cheer','laugh',hat='chef')],time='day',fx='confetti',sfx=['cheer'])),
L("Every Monday, the whole town builds the biggest hat. It's a hat race.",S('street',cam('wide',None,'left'),[A('girl',-2,0,'run','happy',ry=90,x=[-2.8,1.4],hat='cap'),A('bully',-.6,.5,'run','angry',ry=90,x=[-1.6,2.2],hat='top'),A('runner',1,-.4,'run','shock',ry=90,x=[-.4,2.6],hat='helmet')],sfx=['whoosh'])),
L("I'm eleven. My hat is a paper bag. It has never won.",S('room',cam('mid',0),[A('me',0,.2,'hold','sad',hold=dict(o='food',scale=.5,y=1.0,z=1.1))],[O('table',0,1)],time='inside',sfx=[['wah',.5]])),
L("But every week, the mayor wins. His hat is the biggest, and the weirdest.",S('townhall',cam('mid',0),[A('mayor',0,.4,'cheer','smug')],[O('ufo',0,-.5,y=3.4,scale=.8)],time='day',sfx=['cheer'])),
L("It's round and silver. It hums a little. And it always hovers above his head.",S('townhall',cam('close',0,'rise',rise=2),[A('mayor',0,0,'idle','neutral')],[O('ufo',0,-.3,y=3.6,scale=.7)],time='day',sfx=[['riser',.1]])),
L("The mayor said, it's a very strong hat. Very strong.",S('townhall',cam('face',0,'zoom'),[A('mayor',0,0,'idle','smug')],time='day'),who='mayor'),
L("This Monday, he chose pancakes for snow. And honestly, I was fine with that.",S('street',cam('mid',0),[A('girl',0,0,'eat','happy')],time='day',fx='snow',sfx=['pop'])),
L("Then he wanted snow forever. No Tuesday. No Wednesday. Only snow Mondays.",S('townhall',cam('mid',0),[A('mayor',0,.4,'point','evil')],[O('ufo',0,-.5,y=3.4,scale=.8)],time='storm',fx='snow',vignette=.4,sfx=['boom'])),
L("The pancakes got deeper. The school roof creaked. Someone had to beat his hat.",S('street',cam('wide',None,'pull'),[A('teacher',-1.8,.4,'scared','shock',ry=30),A('me',0,.8,'idle','scared'),A('girl',1.8,.4,'scared','shock',ry=-30)],[O('house',-4,-5),O('house',4,-5)],time='storm',fx='snow',shake=.3)),
L("I couldn't make a bigger hat. But I knew one thing. Hats can be stacked.",S('street',cam('close',0,'zoom'),[A('me',0,0,'idle',['sad','smug'])],time='storm',sfx=['sparkle'])),
L("I begged everyone. The baker's chef hat. Grandma's pot. The bully's bucket.",S('street',cam('wide',None),[A('baker',-2,0,'hold','happy',hat='chef'),A('grandma',-.6,0,'hold','happy',hat='party'),A('bully',.8,0,'hold','smug',hat='top'),A('me',2.1,0,'point','happy',ry=-50)],time='storm',sfx=['pop'])),
L("A tower of hats, taller than the town hall. And I stood under it.",S('townhall',cam('high',None,'rise',d=15),[A('me',0,.4,'strain','happy',hat='party')],[O('crate',0,-.4,y=1.8,scale=1.5),O('crate',0,-.4,y=3.2,scale=1.3),O('crate',0,-.4,y=4.4,scale=1.1)],time='storm',shake=.2,sfx=['thud','thud','thud'])),
L("The mayor's hat shook. Then it opened a little door. And a tiny green face looked out.",S('townhall',cam('close',0),[A('mayor',0,0,'freeze','shock')],[O('ufo',0,-.3,y=3.6,scale=.7)],time='storm',vignette=.45,sfx=['sparkle','riser']),post=.4),
L("It was a UFO! The mayor was never in charge. His hat was parked over his head.",S('townhall',cam('wide',None,'pull'),[A('mayor',-1.4,0,'handsup','shock',ry=40)],[O('ufo',0,-1,y=2.8,scale=1.1)],time='storm',flash=1,sfx=['boom','pop'],big=dict(text='UFO!',color='#8ff0c8'))),
L("They'd been steering the weather all along. They loved pancakes and confetti.",S('sky',cam('mid',None),[],[O('ufo',0,-1,y=1,scale=1.1)],time='day',fx='confetti',sfx=['cheer'])),
L("I said, I'm the biggest hat now. So I choose the weather. Sunshine, please.",S('townhall',cam('mid',0),[A('me',0,.4,'cheer','laugh')],[O('crate',0,-.4,y=2.4,scale=1.4)],time='day',fx='sparkle',sfx=['sparkle','cheer'])),
L("The clouds cleared. The pancakes melted. And the aliens waved, hello.",S('sky',cam('wide',None),[],[O('ufo',-1.2,-1,y=1,scale=.9),O('ufo',1.4,-1.4,y=1.6,scale=.7)],time='day',sfx=['pop'])),
L("They only wanted to say hi. And they only had a hat, because it was fashion.",S('townhall',cam('mid',None),[A('me',-1.1,0,'wave','happy',ry=60),A('mayor',1.4,0,'wave','laugh',ry=-60)],[O('ufo',.2,-1.4,y=3,scale=.8)],time='day',fx='hearts',fxat=[0,2,0])),
L("The whole town cheered. I was Weather Boss for one whole Monday.",S('street',cam('far',None,'rise',d=15,rise=3),[A('me',0,.4,'dance','laugh',hat='party')],time='day',fx='confetti',sfx=['cheer'])),
L("Then my phone buzzed. It said, tomorrow, biggest hat takes Tuesday too.",S('street',cam('close',0),[A('me',0,0,'hold','shock',hold=dict(o='phone',scale=.5,y=1.0,z=1.1))],time='night',vignette=.4,sfx=['ding'])),
L("I looked up. Something the size of the moon was wearing a hat.",S('sky',cam('far',None,'pull',d=18,y=2),[],[O('ufo',0,-8,y=6,scale=7)],time='night',vignette=.5,shake=.3,sfx=['boom',['riser',.2]]),post=.6),
])
