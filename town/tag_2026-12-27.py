"""Stories vom 2026-12-27 (A: Mayor's chair = Taube, B: vierter Klopfer = ich von morgen, C: Donnerstag muss gelogen werden = Geburtstagsueberraschung)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
D='2026-12-27'
TAGS_F=['shorts','inthistown','in this town','story','storytime','funny story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
TAGS_S=['shorts','inthistown','in this town','story','storytime','scary story','plot twist','animation','3d animation','blocky animation','cartoon','fyp']
def mk(slug,meta,lines):
    lines[0],lines[1]=lines[1],lines[0]   # Regel-Zeile zuerst, Hook als Zeile 1
    save(f'{D}_town_{slug}',meta,lines)
V=lambda v,p=1.0,s=1.0: dict(voice=v,pitch=p,speed=s)
def vo(c):
    return {**c,'bully':{**c['bully'],'voice':V('am_michael',1.05,1.1)},'grandma':{**c['grandma'],'voice':V('af_bella',.92,.98)},'baker':{**c['baker'],'voice':V('af_sky',1.0,1.05)},'teacher':{**c['teacher'],'voice':V('af_heart',1.0,1.05)}}
# ================= A: Mayor's chair (silly)
me=dict(shirt='#ff9f1c',logo='G',hair='spiky',hairColor='#3b2a1a',skin='tan',pants='#2d6a4f',shoes='#ffffff')
cast=vo({**folk,'me':me,'gary':dict(kind='pigeon'),'baby':dict(shirt='#9bd8ff',skin='light',hair='bald',pants='#ffffff',belly=1,voice=V('am_puck',1.3,1.0)),'dog':dict(kind='dog'),
 'janitor':dict(shirt='#6b7280',pants='#374151',hat='cap',skin='brown',stache='#2a1c18')})
mk('a',dict(title="In This Town, My Pigeon Became The Mayor 🐦 #shorts",topic="Whoever sits in the mayor's chair first rules for a day; pigeon mayor Gary bans Mondays; she only sat first because she follows my cookie crumbs",mood='silly',twist=19,music_changes=[[8,'chase'],[17,'spooky'],[21,'sweet']],silence=[18],
 description="In this town, whoever sits in the mayor's chair first becomes mayor for one day. Today it's my pigeon. She banned Mondays. Would you have given her the cookie?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_F,caption="My pigeon is the mayor. She banned Mondays. 🐦 Would YOU hand her a cookie? #inthistown #story #storytime #plottwist #funny #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("Today the mayor is my pigeon. She just banned Mondays.",S('townhall',cam('mid',None,'push'),[A('gary',0,.4,'idle','smug',scale=1.2,y=1.0)],[O('chair',0,-.6,scale=1.3)],fx='confetti',sfx=['cheer'])),
L("In this town, whoever sits in the mayor's chair first is mayor until midnight.",S('townhall',cam('wide',None),[A('baker',-1.8,0,'point','happy',ry=40),A('teacher',1.8,0,'point','neutral',ry=-40)],[O('chair',0,-1,scale=1.2)],sfx=[['ding',.3]])),
L("The mayor makes one law. Any law. Everyone must obey.",S('street',cam('mid',0),[A('teacher',0,0,'point','angry')],[O('megaphone',1.4,.6)]),who='teacher'),
L("Yesterday it was a baby. His law: everything is nap time.",S('townhall',cam('mid',0),[A('baby',0,0,'sit','sleepy',y=.4,scale=.6)],[O('chair',0,-.6,scale=1.3)]),S('street',cam('wide',None),[A('baker',-1.6,0,'lie','sleepy'),A('teacher',1.2,.4,'sit','sleepy',y=.2)],sfx=['tick'])),
L("The day before, a dog. Every lamppost became a holy place.",S('street',cam('mid',None),[A('dog',-1,0,'idle','happy',ry=50),A('runner',1.2,0,'wave','shock',ry=-50)],[O('lamp',-.2,-1.2,scale=1.2),O('lamp',2.4,-2)],sfx=[['bark',.3]])),
L("So every morning, the whole town races to the chair. It's a marathon.",S('street',cam('wide',None,'left'),[A('runner',-2,0,'run','happy',ry=90,x=[-2.8,2.2]),A('baker',0,-.9,'run','scared',ry=90,x=[-2.4,1.2]),A('girl',-1,.7,'run','shock',ry=90,x=[-3,1.6])],sfx=['whoosh'])),
L("I'm eleven, and fast. But I have a pigeon named Gary.",S('park',cam('mid',None),[A('me',-.9,0,'wave','happy',ry=40),A('gary',1,.4,'idle','happy',ry=-40,scale=1.1)])),
L("Gary follows me everywhere. I think it's because she loves me.",S('park',cam('mid',0,'push'),[A('me',-.4,0,'walk','love',ry=0,x=[-1.6,.4]),A('gary',-1.4,.9,'walk','happy',ry=0,x=[-2.4,-.6])],fx='hearts',fxat=[0,2,0],sfx=['sparkle'])),
L("This morning, Gary beat the whole town to the chair.",S('townhall',cam('wide',None,'pull'),[A('gary',0,.6,'cheer','smug',scale=1.2,y=1.0),A('baker',-2.2,-.2,'shock','shock',ry=40),A('teacher',2.1,-.2,'scared','shock',ry=-40)],[O('chair',0,-.6,scale=1.3)],sfx=['pop'])),
L("Her first law? No more Mondays. Everyone cheered.",S('townhall',cam('mid',None),[A('gary',0,.4,'idle','smug',scale=1.2,y=1.0),A('girl',-1.7,.4,'cheer','laugh',ry=30)],[O('chair',0,-.6,scale=1.3)],fx='confetti',sfx=['cheer'])),
L("Her second law? Every roof belongs to pigeons.",S('street',cam('high',None,'pull',d=13),[A('me',0,1,'scared','shock')],[O('house',-5,-5),O('house',5,-5)],fx='dust',sfx=['whoosh'])),
L("Her third law? Humans must say, coo, before every sentence.",S('street',cam('mid',None),[A('baker',-1.1,0,'point','shock',ry=60,tag='coo'),A('teacher',1.2,0,'point','angry',ry=-60,tag='COO')]),who='baker'),
L("Coo, this is a disaster. Coo, who let a bird run the town?",S('class',cam('mid',0),[A('teacher',0,-1,'point','angry')]),who='teacher'),
L("The town blamed me. Because she's my pigeon.",S('street',cam('wide',0,'push'),[A('me',0,1.2,'scared','sad',ry=0),A('baker',-2.3,-.6,'point','angry',ry=40),A('teacher',-.8,-1.2,'point','angry',ry=15),A('bully',.9,-1.2,'point','smug',ry=-15),A('grandma',2.3,-.4,'point','angry',ry=-40)])),
L("I had until midnight to take the chair back. Or live in the street forever.",S('street',cam('face',0,'zoom'),[A('me',0,0,'idle',['shock','angry'])],time='sunset',sfx=[['tick',.2],['tick',.8]])),
L("But a mayor can't be moved. It's a rule. She had to leave on her own.",S('townhall',cam('mid',0),[A('gary',0,.4,'idle','smug',scale=1.2,y=1.0)],[O('chair',0,-.6,scale=1.3)],time='sunset')),
L("So I went home. I got my cookie. I am a genius.",S('kitchen',cam('mid',0),[A('me',0,.2,'hold','evil',hold=dict(o='food',scale=.6,y=1.0,z=1.1))],[O('table',0,-1)],time='inside')),
L("I held it high. I walked toward the town hall. Gary followed.",S('street',cam('wide',None,'left'),[A('me',-1.8,0,'walk','smug',ry=90,x=[-2.6,-.6],hold=dict(o='food',scale=.6,y=1.0,z=1.1)),A('gary',-2.6,.8,'walk','happy',ry=90,scale=1.1,x=[-3,-1.4])],time='night')),
L("And that's when I got it. She never beat anyone to the chair.",S('townhall',cam('face',0,'zoom'),[A('me',0,0,'idle','shock')],time='night',vignette=.4,sfx=['riser'])),
L("Every morning, I walk past the chair with cookie crumbs in my pocket.",S('townhall',cam('mid',0),[A('me',0,.4,'walk','shock',ry=0),A('gary',-1.4,.6,'walk','happy',ry=40)],[O('chair',1.8,-1,scale=1.3)],time='day'),S('townhall',cam('close',0),[A('gary',0,0,'eat','happy',y=.7,scale=1.3)],[O('chair',0,-1.2,scale=1.3)],time='day')),
L("Gary just follows my pocket. Whoever feeds her is the real mayor.",S('townhall',cam('mid',0),[A('me',0,.4,'idle','evil',ry=0)],[O('chair',1.8,-1,scale=1.3)],time='night',sfx=['boom']),post=.5),
L("At 11:59, I dropped the cookie. Gary hopped off the chair.",S('townhall',cam('wide',None,'push'),[A('gary',0,.2,'walk','happy',scale=1.2,x=[0,-1.8]),A('me',-2,.6,'point','smug',ry=70,hold=dict(o='food',scale=.5,y=1.0,z=1.1))],[O('chair',0,-.8,scale=1.3),O('clock',2.4,-3,y=2)],time='night',sfx=['tick','ding'])),
L("Midnight. The chair was empty. And I was closest.",S('townhall',cam('mid',0,'zoom'),[A('me',0,.4,'idle','evil')],[O('chair',0,-.8,scale=1.3)],time='night',sfx=[['ding',.1]]),post=.2),
L("I sat down. The town cheered. I was mayor.",S('townhall',cam('mid',0),[A('me',0,.2,'sit','laugh',y=.8)],[O('chair',0,-.4,scale=1.3)],fx='confetti',sfx=['cheer','pop'],flash=1)),
L("My first law was easy. No more Mondays. Wait. Gary already did that.",S('townhall',cam('close',0),[A('me',0,0,'idle',['laugh','shock'])]),post=.2),
L("So I banned pigeons. Then, outside, something very large said, coo.",S('street',cam('far',None,'rise',d=16,y=1.5,rise=3),[A('gary',0,-8,'idle','evil',scale=6,y=-1)],time='night',vignette=.45,sfx=['boom',['riser',.2]]),post=.6),
])
# ================= B: fourth knock (spooky)
me=dict(shirt='#e8453c',logo='N',hair='short',hairColor='#2a1c18',skin='light',pants='#2f3d6b',shoes='#ffd93d',stripes='#5ec8ff')
cast=vo({**folk,'me':me,'me2':{**me,'voice':V('am_puck',.85,.9)},'dog':dict(kind='dog')})
mk('b',dict(title="In This Town, Never Answer The Fourth Knock 🚪 #shorts",topic="Nobody answers a fourth knock; it is you from tomorrow trying to warn you; a fifth knock follows",mood='spooky',twist=17,music_changes=[[8,'spooky'],[14,'chase'],[18,'sweet'],[23,'spooky']],silence=[10,11,12],
 description="In this town, nobody ever opens the door for a fourth knock. Last night I did. The one outside wore my face and my scarf. Would you have opened the door?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_S,caption="Four knocks. I opened the door. He had my face. 🚪 Would YOU have opened it? #inthistown #story #storytime #plottwist #scarystory #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("Last night I opened the door. And the kid outside was wearing my face.",S('room',cam('mid',None,'push'),[A('me',-1.2,.4,'scared','shock',ry=40),A('me2',1.3,0,'idle','sad',ry=-40)],[O('door',0,-2.5)],time='night',vignette=.45,sfx=[['riser',.2]])),
L("In this town, nobody ever opens the door for a fourth knock.",S('street',cam('mid',None,'push'),[A('mom',0,0,'point','scared')],[O('door',1.8,-1),O('house',-4,-6)],time='night',sfx=['door'])),
L("Three knocks is the mailman. Or a neighbor. Or a friend with cake.",S('kitchen',cam('mid',0),[A('mom',0,0,'hold','happy',hold=dict(o='cake',scale=.6,y=.95,z=1.1))],[O('door',2,-2)],time='inside',sfx=['door','door','door'])),
L("Four knocks is something else. Nobody here has ever checked.",S('street',cam('wide',None),[A('teacher',-1.6,0,'idle','scared',ry=40),A('baker',1.6,0,'idle','scared',ry=-40)],[O('house',0,-6)],time='sunset')),
L("Mrs. Pell ignored a fourth knock last month. Next morning, a tree fell on her porch.",S('street',cam('mid',None),[A('grandma',1,0,'scared','shock',ry=-40)],[O('house',-2,-3,x=-2),O('tree',-1.6,-1,rz=75)],time='day',sfx=['thud'])),
L("The baker ignored one in spring. Next morning, his shop was full of soup.",S('street',cam('mid',0),[A('baker',0,0,'handsup','shock')],[O('shop',0,-4,text='BAKERY'),O('food',-1.6,.4),O('food',1.7,.2)],time='day',sfx=['pop'])),
L("Everyone calls that a coincidence. Everyone here loves coincidences.",S('class',cam('mid',0),[A('teacher',0,-1,'point','smug')]),who='teacher'),
L("I'm eleven. I always wear my grandma's blue scarf.",S('room',cam('close',0),[A('me',0,0,'idle','happy')],time='inside')),
L("Last night, my parents were out. The house was dark, and I was alone with the dog.",S('room',cam('mid',None,'push'),[A('me',-.9,0,'sit','scared',y=.1,ry=40),A('dog',1.3,.4,'idle','scared',ry=-40)],time='night',vignette=.4)),
L("Knock. Knock. Knock. Three knocks. I relaxed.",S('room',cam('wide',None),[A('me',-1.5,.6,'idle','happy',ry=40),A('dog',1.5,.6,'idle','happy',ry=-40)],[O('door',0,-3)],time='night',sfx=['door',['door',.6],['door',1.2]])),
L("Then I heard it.",S('room',cam('close',0),[A('me',0,0,'freeze','scared')],time='night',vignette=.6,sfx=['heartbeat']),post=.6),
L("Knock.",S('room',cam('face',0),[A('me',0,0,'idle','shock')],time='night',vignette=.65,sfx=['door','boom'],flash=1),pre=.2,post=.8),
L("The dog ran under the bed. Then a voice said, quickly, open up.",S('room',cam('mid',None),[A('me',-1,.2,'scared','scared',ry=40)],[O('door',1.8,-2.5),O('bed',-2.4,-.6)],time='night',vignette=.5,sfx=[['riser',.2]])),
L("It was my voice. But older. Tired.",S('room',cam('close',0),[A('me',0,0,'idle',['scared','shock'])],time='night',vignette=.5)),
L("I thought about the tree. And the soup. And I opened the door.",S('room',cam('mid',0,'zoom'),[A('me',0,.2,'creep','scared',ry=160)],[O('door',0,-2.5)],time='night',sfx=['door'])),
L("He wore my blue scarf. With a burnt corner.",S('room',cam('mid',None),[A('me',-1.3,.6,'idle','shock',ry=40),A('me2',1.2,.2,'idle','sad',ry=-40)],time='night',vignette=.4)),
L("My scarf has no burnt corner. Not yet.",S('room',cam('face',0,'zoom'),[A('me',0,0,'idle',['shock','scared'])],time='night',vignette=.5,sfx=['heartbeat'])),
L("I'm you, from tomorrow. A fourth knock is always yourself, trying to save you.",S('room',cam('close',0),[A('me2',0,0,'idle','sad')],time='night'),who='me2'),
L("That's why nobody ever hears the warning. Nobody ever opens the door.",S('street',cam('far',None,'pull',d=15),[],[O('house',-5,-6,color='#ffb35c'),O('house',0,-7,color='#8fdc7a'),O('house',5,-6,color='#6a4cd9')],time='night',vignette=.4,sfx=['sparkle'])),
L("He had only a few seconds. His hands were already fading.",S('room',cam('mid',0),[A('me2',0,0,'idle','sad',x=[0,0])],time='night',sfx=['whoosh'],vignette=.5)),
L("Don't go to the kitchen at noon. And don't trust the toaster.",S('room',cam('close',0),[A('me2',0,0,'point','scared')],time='night',vignette=.4),who='me2',post=.3),
L("Then he faded away, like smoke from a candle.",S('room',cam('mid',None),[A('me',-1.2,.6,'idle','shock',ry=40),A('me2',1.2,.2,'idle','sad',ry=-40)],time='night',fx='smoke',sfx=['whoosh'])),
L("I locked the door. I swear. I sat on the floor for hours.",S('room',cam('mid',0),[A('me',0,0,'sit','scared',y=.1),A('dog',1.4,.6,'idle','scared',ry=-40)],time='night',vignette=.45)),
L("In the morning, nothing happened. I almost forgot all of it.",S('kitchen',cam('mid',0),[A('me',0,.2,'eat','happy')],[O('table',0,1),O('food',.8,1,y=1.45)],time='day')),
L("Then at noon, I smelled something burning. From the toaster.",S('kitchen',cam('close',0),[A('me',0,0,'idle','shock')],time='day',fx='smoke',fxat=[1,1,1],sfx=['riser'])),
L("I ran. And that night, someone knocked. Knock. Knock. Knock. Knock. Knock.",S('room',cam('mid',0,'push'),[A('me',0,.2,'scared','scared',ry=160)],[O('door',0,-2.5)],time='night',vignette=.6,sfx=['door',['door',.4],['door',.8],['door',1.2],['door',1.6]]),post=.6),
])
# ================= C: Thursday lies (sweet)
me=dict(shirt='#7b5cff',logo='B',hair='pigtails',hairColor='#3a2a20',lash=1,skin='brown',pants='#f4b400',shoes='#ff5a7a')
cast=vo({**folk,'me':me})
mk('c',dict(title="In This Town, Everyone Must Lie On Thursdays 🎂 #shorts",topic="Every Thursday everyone must lie; everyone says they forgot my birthday; their lies mean a surprise party; grandma's pony cliffhanger",mood='sweet',twist=17,music_changes=[[7,'sweet'],[13,'chase'],[17,'silly'],[23,'chase']],silence=[16],
 description="In this town, everyone must lie on Thursdays, even the weather report. Today is my birthday, and everyone says they forgot. Would you have believed them?\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.",
 tags=TAGS_F,caption="Everyone forgot my birthday. Or did they? 🎂 Would YOU have believed them? #inthistown #story #storytime #plottwist #funny #animation #3danimation #cartoon #fyp #shorts",cast=cast),[
L("It's my birthday, and my whole family just said they forgot it.",S('kitchen',cam('mid',None,'push'),[A('me',-1.2,0,'idle','sad',ry=50),A('mom',1.2,0,'idle','smug',ry=-50)],[O('table',0,1.4)],time='inside',sfx=[['wah',.5]])),
L("In this town, everyone must lie on Thursdays. Even the weather report.",S('street',cam('wide',None),[A('teacher',-1.8,0,'point','smug',ry=40),A('baker',1.8,0,'point','smug',ry=-40)],[O('sign',0,-2,text='THURSDAY')],sfx=[['ding',.3]])),
L("Today's forecast: sunny and warm, says the guy in the pouring rain.",S('street',cam('mid',0),[A('runner',0,0,'point','smug')],time='storm',fx='rain',sfx=['whoosh'])),
L("Ask for directions, and you must walk the opposite way. Everyone knows that.",S('street',cam('wide',None,'left'),[A('girl',-1,0,'point','smug',ry=90),A('me',1.3,0,'walk','neutral',ry=-90,x=[1.3,-.2])])),
L("Say, I'm fine, thanks. That means you're having the worst day ever.",S('park',cam('mid',0),[A('grandma',0,0,'cry','laugh')])),
L("On Thursdays, the whole town sounds like a bad joke. I love it.",S('street',cam('far',None,'rise',d=14,rise=2),[A('baker',-2,0,'laugh','laugh'),A('teacher',2,0,'laugh','smug')])),
L("But Thursday is also my birthday, this year. Which is not great.",S('room',cam('mid',0),[A('me',0,0,'idle','sad')],[O('bed',2,-.4)],time='inside')),
L("Mom said, I'm going to the office today. She had flour on her sleeve.",S('kitchen',cam('mid',0),[A('mom',0,0,'wave','smug',apron=1)],[O('door',2.2,-2)],time='inside')),
L("Dad said, I hate surprises. Then he laughed and hid a balloon.",S('street',cam('mid',0),[A('runner',0,0,'wave','smug',hold=dict(o='balloon',scale=.6,y=1.3,z=-.4))],sfx=['pop'])),
L("The baker said, Your cake order? Never heard of it.",S('street',cam('close',0),[A('baker',0,0,'idle','smug')],[O('shop',2.2,-3,text='BAKERY')]),who='baker'),
L("I felt so sad. Everyone had forgotten me.",S('park',cam('far',None,'pull',d=13),[A('me',0,0,'sit','cry',y=.0)],[O('bench',0,-.8)],time='sunset',sfx=[['wah',.6]])),
L("Even Grandma said, I did not knit you a sweater. Honest.",S('park',cam('mid',None),[A('grandma',-1.1,0,'idle','smug',ry=60),A('me',1.2,.2,'idle','sad',ry=-60)])),
L("Even Brick the bully said, I really, really hate you.",S('school',cam('mid',None),[A('bully',-1.1,0,'point','smug',ry=60),A('me',1.2,.2,'idle','sad',ry=-60)]),who='bully'),
L("Then he said, Please don't come to the park at three. I mean it.",S('school',cam('close',0),[A('bully',0,0,'idle','evil')]),who='bully'),
L("Then I remembered. Today is Thursday. Everybody is lying.",S('street',cam('face',0,'zoom'),[A('me',0,0,'idle',['sad','shock'])],sfx=['sparkle'])),
L("I forgot your birthday means, I remember it. Obviously!",S('street',cam('mid',0),[A('me',0,0,'cheer','laugh')],sfx=['pop'])),
L("The flour, the balloon, the cake order. Everything was a clue.",S('street',cam('wide',None),[A('mom',-2,-.4,'wave','smug',ry=30),A('runner',0,-1,'wave','smug'),A('baker',2,-.4,'wave','smug',ry=-30)],[O('balloon',-1,-3,y=3),O('cake',1.4,-2)],fx='sparkle')),
L("So I did exactly what they told me not to. I went to the park at three.",S('street',cam('wide',None,'left'),[A('me',-1.6,0,'run','happy',ry=90,x=[-2.8,2.2])],sfx=['whoosh'])),
L("SURPRISE!",S('park',cam('wide',None,'push'),[A('me',0,1.2,'cheer','shock'),A('baker',-2.3,-.6,'cheer','laugh',ry=30),A('grandma',2.2,-.8,'cheer','laugh',ry=-30),A('bully',-.9,-1.4,'cheer','happy'),A('mom',.9,-1.4,'cheer','happy')],[O('balloon',-1.8,-2,y=3),O('balloon',1.8,-2.2,y=3.4,color='#4aa3ff'),O('table',0,-3.2),O('cake',0,-3.2,y=1.4)],fx='confetti',sfx=['cheer','pop','pop'],flash=1)),
L("Brick had made the cake. He hates baking. Which means he loves it.",S('park',cam('mid',None),[A('bully',-1,0,'hold','smug',ry=40,hold=dict(o='cake',scale=.6,y=.95,z=1.1)),A('me',1.2,0,'laugh','love',ry=-50)],fx='hearts',fxat=[0,2,0])),
L("He said, Happy birthday. And I know exactly what he meant.",S('park',cam('close',0),[A('bully',0,0,'idle','smug')],sfx=['ding']),who='bully'),
L("It was the best Thursday in town history.",S('park',cam('far',None,'rise',d=15,rise=3),[A('me',0,.4,'dance','laugh')],[O('balloon',-2,-2,y=3),O('balloon',2,-2,y=3.4)],fx='confetti',sfx=['cheer'])),
L("Then Grandma said, There is definitely no pony for you. None at all.",S('park',cam('mid',None),[A('grandma',-1.1,0,'point','smug',ry=60),A('me',1.2,.2,'idle','shock',ry=-60)]),who='grandma'),
L("Behind the trees, something neighed. And it was wearing a bow.",S('park',cam('far',None,'push',d=15,y=1.5),[A('me',0,1,'idle','shock',ry=180)],[O('tree',-3,-6),O('tree',3,-6.5),O('balloon',0,-7,y=2,color='#ff5a7a')],vignette=.4,sfx=['boom',['riser',.2]]),post=.6),
])
