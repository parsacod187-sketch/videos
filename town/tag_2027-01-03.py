"""2027-01-03: 4 Shorts + 1 Meme. Experiment: zweiter Haken in Zeile 2-3 (Knall + neues Bild)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
D='2027-01-03'
BASE=['shorts','inthistown','in this town','story','storytime','plot twist','animation','3d animation','blocky animation','cartoon','funny animals','fyp']
V=lambda v,p=1.0,s=1.0: dict(voice=v,pitch=p,speed=s)
END='\n\nOriginal fictional story. Blocky 3D animation and voices made with AI and code.'
HT=' #inthistown #story #storytime #plottwist #animation #3danimation #cartoon #fyp #shorts'
LIKE=lambda t: dict(text=t,color='#ffd23f',size=100,y=330)
def mk(slug,at,meta,lines): save(f'{D}_town_{slug}',{**meta,'publish_at':at},lines)
# ============ A Kuh waehlt Kleidung
me=dict(shirt='#7b5cff',logo='R',hair='spiky',hairColor='#222222',skin='brown',pants='#2b2f3d',shoes='#ffffff')
cast={**folk,'me':me,'cow':dict(kind='cow',scarf='#e5383b')}
mk('a','2027-01-03T08:00:00Z',dict(title="In This Town, The Cow Picks Your Outfit 🐄 #shorts",topic="The cow picks everyone's outfit; pajamas mean tomorrow's blizzard, she feels the weather; kid refuses, shirt shrinks, freezes; next outfit is swimsuits",mood='silly',twist=8,music_changes=[[3,'chase'],[6,'spooky'],[8,'silly']],silence=[7],
 description="In this town, the cow picks everyone's outfit, and today she picked pajamas. I said no. Big mistake. What do you wear tomorrow, swimsuit or a boat?"+END,tags=BASE+['cow','funny story'],caption="The cow picked pajamas. I said no. 🐄 A: swim or B: build a boat?"+HT+" #funny",cast=cast),[
L("In this town, the cow picks everyone's outfit! And today she picked pajamas!",S('street',cam('mid',None,'zoom'),[A('cow',1.2,.3,'point','smug',ry=-35,scale=1.3),A('baker',-1.1,0,'idle','sleepy',ry=30,look_=dict(hat='beanie'))],[O('slippers',-1.1,1.0)],sfx=['boom','pop'],shake=.4,big=dict(text='PAJAMAS!'))),
L("The baker baked in his nightcap. The teacher taught in slippers.",S('kitchen',cam('mid',None),[A('baker',0,0,'idle','sleepy',look_=dict(hat='beanie'))],[O('cake',1.6,.3)],time='inside'),S('class',cam('mid',None),[A('teacher',0,0,'idle','sleepy')],[O('slippers',0,1.0)],time='inside',sfx=['pop'])),
L("Only I said no. I wore my best suit. And the cow turned her head. Slowly.",S('street',cam('mid',0),[A('me',0,0,'idle','smug',look_=dict(hat='top'))]),S('street',cam('close',0,'zoom'),[A('cow',0,0,'idle','evil',noblink=1)],vignette=.5,sfx=['boom',['riser',.3]])),
L("Her bell went dong! And my suit shrank!",S('street',cam('mid',None),[A('me',-1,0,'scared','shock',ry=30),A('cow',1.3,.2,'idle','smug',ry=-40,scale=1.3)],shake=.8,flash=1,sfx=['boom','pop'],big=dict(text='DONG!'))),
L("Buttons flew everywhere! Pop! Pop! Pop!",S('street',cam('close',0),[A('me',0,0,'handsup','shock')],fx='confetti',sfx=['pop',['pop',.5],['pop',1.0]])),
L("Everybody laughed. So I ran away. And hid behind a crate.",S('street',cam('wide',None),[A('baker',-2.6,-1.2,'laugh','laugh',ry=30),A('teacher',2.6,-1.2,'laugh','laugh',ry=-30),A('me',0,1.2,'run','sad',ry=90,x=[-1,1])],sfx=['whoosh']),S('yard',cam('mid',0),[A('me',-.3,0,'sit','sad')],[O('crate',1.5,-.6)],time='night')),
L("That night, the cow stood in my yard. Staring at the sky.",S('yard',cam('wide',None),[A('cow',1,.3,'idle','neutral',ry=-30,scale=1.2),A('me',-1.6,.3,'creep','scared',ry=20)],time='night',vignette=.5,sfx=['heartbeat'])),
L("I looked up too. Snow. In July!",S('yard',cam('mid',None),[A('me',-1,0,'idle','shock',ry=10),A('cow',1.2,.2,'idle','neutral',ry=-30,scale=1.2)],fx='snow',time='night',sfx=['ding'])),
L("The cow wasn't bossy. She can feel tomorrow's weather!",S('yard',cam('close',0),[A('cow',0,0,'idle','smug')],fx='snow',time='night',sfx=['sparkle'])),
L("Pajamas means snow. Sunglasses means sun. The whole town stayed warm.",S('street',cam('wide',None),[A('baker',-1.6,0,'cheer','happy'),A('teacher',0,.2,'cheer','happy'),A('runner',1.6,0,'cheer','happy')],fx='snow',time='day',sfx=['cheer'])),
L("And me? I was an ice cube in a tiny shirt.",S('street',cam('mid',0),[A('me',0,0,'freeze','frozen')],fx='snow',sfx=['wah'])),
L("The cow sighed. And gave me her scarf. It smelled like hay.",S('street',cam('mid',None),[A('me',-1.1,0,'hold','love',ry=40,hold=dict(o='scarf',scale=.7,y=1.2,z=1.1)),A('cow',1.3,.2,'idle','smug',ry=-40,scale=1.3)],fx='hearts',sfx=['sparkle'])),
L("Then I saw tomorrow's outfit. Swimsuits!",S('townhall',cam('mid',None),[A('cow',0,.5,'point','smug')],[O('pool',-2.4,-1.4)],sfx=['boom'],big=dict(text='SWIMSUITS?!'))),
L("So what do we do? A, swim! Or B, build a boat?",S('street',cam('mid',None),[A('me',-1,0,'shrug','scared',ry=15),A('cow',1.2,.2,'idle','smug',ry=-35,scale=1.3)],sfx=['riser'],big=LIKE("A or B?"))),
])
# ============ B Eule gibt vergessene Versprechen zurueck
me=dict(shirt='#ff8a3d',logo='M',hair='short',hairColor='#2a1c18',skin='tan',pants='#3a4a6a',shoes='#ffffff')
cast={**folk,'me':me,'owl':dict(kind='owl'),'grandpa':dict(shirt='#8a6a4a',pants='#4a4a5a',hair='bald',beard='#dcdcdc',stache='#dcdcdc',glasses=1,skin='light',voice=V('am_michael',.85,.9))}
PP=lambda t,ink='#ff8a00': dict(o='paper',text=t,ink=ink,scale=.52,y=1.3,z=1.15)
mk('b','2027-01-03T10:00:00Z',dict(title="In This Town, An Owl Returns Your Forgotten Promises 🦉 #shorts",topic="An owl returns every forgotten promise; kid promised at five to visit Grandpa every Sunday; lamps go dark until he goes; Grandpa set the table for two for three years and kept his own promise to wait",mood='sweet',twist=7,music_changes=[[1,'sweet'],[3,'spooky'],[9,'sweet']],silence=[3],
 description="In this town, an owl returns every promise you forgot. Tonight she knocked on my window with one I made at five. Who is waiting for you? A friend, or family?"+END,tags=BASE+['owl','heartwarming','sweet story'],caption="The owl brought back a promise I forgot. 🦉 A: a friend or B: family?"+HT+" #heartwarming",cast=cast),[
L("In this town, an owl returns every promise you forgot! And tonight she knocked on my window!",S('room',cam('mid',None,'zoom'),[A('me',-1,0,'scared','scared',ry=40),A('owl',1.3,0,'idle','neutral',ry=-50,noblink=1,scale=1.2)],[O('bed',-2.3,-.6)],time='night',vignette=.4,sfx=['boom','door'],shake=.4,big=dict(text='YOU PROMISED!'))),
L("She dropped a tiny paper. In crayon. From when I was five.",S('room',cam('close',0),[A('me',0,0,'hold','shock',hold=PP('I PROMISE'))],time='night',sfx=['ding'])),
L("I promise to visit Grandpa. Every single Sunday.",S('room',cam('close',0),[A('me',0,0,'hold','sad',hold=PP('EVERY SUNDAY'))],time='night',sfx=[['wah',.4]])),
L("I hadn't gone in three years. The owl blinked. And every lamp in town went out.",S('street',cam('wide',None),[A('owl',0,1,'idle','neutral',scale=1.3,noblink=1)],time='spooky',vignette=.75,flash=1,sfx=['boom'])),
L("She flew ahead. I had to follow, or the lights would stay off.",S('park',cam('wide',None),[A('me',-1.5,.5,'run','scared',ry=90,x=[-2,1]),A('owl',1.3,-.5,'idle','neutral',ry=90)],time='night',vignette=.5,sfx=['whoosh']),S('lake',cam('wide',None),[A('me',0,0,'walk','sad',ry=90,x=[-1.5,1.5])],time='night',vignette=.5)),
L("His house was dark. The door was open. Grandpa? Nobody answered.",S('parlor',cam('mid',None),[A('me',0,.8,'creep','scared')],time='night',vignette=.5,sfx=['door'])),
L("But the table was set. For two. Two cups of tea.",S('parlor',cam('wide',None),[A('me',-2.3,.2,'idle','shock',ry=50)],[O('table',.4,-.4),O('bowl',-.2,-.2,y=1.46),O('bowl',1.0,-.2,y=1.46)],time='night',sfx=['ding'])),
L("He'd set it every Sunday. For three years. And fell asleep waiting.",S('parlor',cam('mid',None),[A('grandpa',.4,0,'sit','sleepy',ry=-20)],[O('table',-1.6,-.4)],time='night',sfx=[['wah',.5]])),
L("I tiptoed in. I poured the tea. And I sat down.",S('parlor',cam('mid',None),[A('me',-1.1,.1,'sit','sad',ry=40),A('grandpa',1.2,0,'sit','sleepy',ry=-40)],[O('table',0,-.8)],time='inside',sfx=['pop'])),
L("Grandpa opened one eye. You're late, champ. The tea is still warm.",S('parlor',cam('close',0),[A('grandpa',0,0,'idle','happy')],time='inside',sfx=['ding']),who='grandpa'),
L("All the lamps in town turned back on. Every single one.",S('street',cam('wide',None),[A('owl',0,1,'idle','happy',scale=1.3)],time='sunset',fx='sparkle',sfx=['sparkle','cheer'])),
L("The owl left one more paper on the table. It was his. It said: I promise to wait.",S('parlor',cam('close',0),[A('grandpa',0,0,'hold','love',hold=PP('I WILL WAIT','#3a86ff'))],time='inside',fx='hearts',sfx=['sparkle'])),
L("So who is waiting for you? A, a friend. Or B, family?",S('parlor',cam('mid',None),[A('me',-1,0,'idle','love',ry=40),A('grandpa',1.1,0,'idle','happy',ry=-40)],time='inside',fx='hearts',big=LIKE("A or B?"))),
])
# ============ C Haeuser gehen spazieren
me=dict(shirt='#2ec4b6',logo='H',hair='bun',hairColor='#2a1c18',skin='light',pants='#3a3f55',shoes='#ffffff',lash=1)
cast={**folk,'me':me,'goose':dict(kind='goose',hat='cop')}
mk('c','2027-01-03T12:00:00Z',dict(title="In This Town, Every House Walks At Midnight 🏠 #shorts",topic="Every house walks to the lake at midnight; mine never moved because of the fence I built between it and Grandma's house; they are best friends",mood='silly',twist=10,music_changes=[[1,'chase'],[3,'silly'],[7,'sweet']],silence=[8],
 description="In this town, every house goes for a walk at midnight, except mine. Until tonight. Should I take the fence down, or build a bigger one?"+END,tags=BASE+['houses','funny story','heartwarming'],caption="My house ran away at midnight. 🏠 A: remove the fence or B: build a bigger one?"+HT+" #funny",cast=cast),[
L("In this town, every house walks at midnight! Except mine. Until tonight!",S('street',cam('wide',None,'zoom'),[A('me',-1.3,1.5,'handsup','scared',ry=30)],[O('house',1.6,-1.0)],time='night',vignette=.4,shake=.7,sfx=['boom','thud'],big=dict(text='IT MOVED!'))),
L("Forty houses stomped down the street. Thump. Thump. Thump.",S('street',cam('wide',None),[A('goose',0,1.2,'idle','shock',ry=20)],[O('house',-2.6,-1.5),O('house',2.6,-1.5)],time='night',shake=.5,shakedecay=0,sfx=['thud',['thud',.6],['thud',1.2]])),
L("Grandma says it's normal. Houses just like to stretch their legs.",S('yard',cam('mid',None),[A('grandma',-.8,.3,'shrug','happy',ry=30),A('me',1.2,.3,'idle','shock',ry=-30)],time='night',sfx=['pop'])),
L("But mine never moved. Not once. Because of the fence I built.",S('yard',cam('wide',None),[A('me',0,1.4,'idle','smug')],[O('house',-2.6,-2.0),O('fence',0,-.8),O('house',2.6,-2.0)],time='sunset',sfx=['ding'])),
L("Tonight the fence cracked. And my house stood up. Right through it!",S('yard',cam('wide',None),[A('me',-1.5,1.4,'scared','shock',ry=30)],[O('house',1.8,-2.0,y=[0,.4]),O('fence',.2,-.8,rz=[0,-40])],time='night',shake=.9,flash=1,sfx=['boom','thud'])),
L("I grabbed the door. It was warm. The house was running!",S('street',cam('mid',0),[A('me',0,0,'run','scared',ry=90,x=[-1,1])],time='night',shake=.4,sfx=['whoosh'])),
L("Past the bakery. Past the school. Past one very shocked goose.",S('street',cam('wide',None),[A('goose',1.6,.4,'idle','shock',ry=-30,scale=1.1)],[O('house',-2.2,-1.5)],time='night',sfx=['whoosh','boing'])),
L("At the lake, all the houses sat in a circle. Quietly. Like friends.",S('lake',cam('wide',None,'pull'),[A('me',0,2.4,'idle','shock',ry=170)],[O('house',-3.2,-2.2),O('house',3.2,-2.2),O('house',0,-5)],time='night',vignette=.4,sfx=['sparkle'])),
L("And in the middle sat Grandma's house. Her windows looked so sad.",S('lake',cam('mid',None,'push'),[A('me',-1.6,1.4,'idle','sad',ry=40)],[O('house',1.3,-1.6)],time='night',vignette=.5,sfx=[['wah',.4]])),
L("My house walked up to hers. And leaned its roof on hers. Like a hug.",S('lake',cam('wide',None),[A('me',0,2.6,'idle','love',ry=170)],[O('house',-1.5,-2.2,x=[-3,-1.5]),O('house',1.5,-2.2)],time='night',fx='hearts',fxat=[0,3,-2],sfx=['sparkle','thud'])),
L("Forty years they sat side by side. Until I built a fence!",S('lake',cam('close',0),[A('me',0,0,'idle',['neutral','shock'])],time='night',vignette=.4,sfx=['boom'])),
L("Oops. I took the fence down. Sorry, house!",S('yard',cam('mid',None),[A('me',-1,.4,'cheer','happy',ry=40)],[O('fence',1.8,-.8,rz=[0,-90])],time='sunset',fx='hearts',sfx=['pop','cheer'])),
L("Both houses sighed. Warm air. Yellow windows. Happy.",S('yard',cam('wide',None),[A('me',0,1.8,'idle','love')],[O('house',-2.2,-2.0),O('house',2.2,-2.0)],time='sunset',fx='hearts',fxat=[0,3,-2])),
L("But now my house wants a walk every night. A, say yes? Or B, build a bigger fence?",S('yard',cam('mid',None),[A('me',0,.4,'shrug','scared')],[O('house',2.4,-2.0)],time='night',sfx=['riser'],big=LIKE("A or B?"))),
])
# ============ D Tauben zaehlen die Familie
me=dict(shirt='#ffcf3f',logo='P',hair='spiky',hairColor='#5a3320',skin='light',pants='#2f6fd6',shoes='#ffffff')
cast={**folk,'me':me,'pg':dict(kind='pigeon'),'pg2':dict(kind='pigeon',color='#a7afc2')}
FRM=lambda f='evil',x=0,**k: O('frame',x,-4.6,y=4.1,who='me',face=f,scale=1.15,**k)
mk('d','2027-01-03T14:00:00Z',dict(title="In This Town, Pigeons Count Your Family 🐦 #shorts",topic="Pigeons count each household at sunset; one extra person is counted, it's the reflection in the hall mirror, which does not laugh and waves to the pigeons; count goes to six",mood='spooky',twist=7,music_changes=[[1,'silly'],[4,'spooky'],[7,'silly'],[8,'spooky']],silence=[4,8],
 description="In this town, the pigeons count your family at sunset. They counted five. We are four. Then my reflection waved at them. Would you cover the mirror, or wave back?"+END,tags=BASE+['pigeon','scary story','mirror'],caption="The pigeons counted five. We are four. 🐦 A: cover the mirror or B: wave back?"+HT+" #scarystory",cast=cast),[
L("In this town, pigeons count your family at sunset! And my house has one extra!",S('street',cam('wide',None,'zoom'),[A('me',0,1.6,'handsup','shock',ry=180),A('pg',-2.3,-.2,'idle','angry',ry=30),A('pg2',2.3,-.2,'idle','angry',ry=-30)],[O('house',0,-3.2)],time='sunset',sfx=['boom','pop'],shake=.4,big=dict(text='FIVE?!'))),
L("They left a red feather on our door. It means someone doesn't belong.",S('street',cam('close',0),[A('pg',0,0,'idle','angry')],time='sunset',vignette=.4,sfx=['ding'],big=dict(text='RED FEATHER',color='#e5383b',size=110))),
L("Mom counted us. Dad, Grandma, me, Mom. Four!",S('kitchen',cam('wide',None),[A('baker',-2.2,0,'idle','happy',ry=30),A('grandma',-.7,.3,'idle','happy',ry=10),A('me',.8,.3,'idle','happy',ry=-10),A('mom',2.3,0,'idle','happy',ry=-30)],time='inside',sfx=['tick',['tick',.4],['tick',.8],['tick',1.2]])),
L("But pigeons never get it wrong. So we searched.",S('street',cam('mid',None),[A('pg',-1,0,'idle','neutral',ry=30),A('pg2',1,0,'idle','neutral',ry=-30)],time='sunset',vignette=.3),S('cellar',cam('mid',0),[A('me',0,0,'creep','scared')],time='spooky',vignette=.5,sfx=['door'])),
L("The attic. The cellar. Under the beds. Nobody.",S('cellar',cam('wide',None),[A('baker',-1.6,.3,'creep','scared',ry=30),A('me',1.4,.5,'creep','scared',ry=-30)],time='spooky',vignette=.55,sfx=['heartbeat'])),
L("Then the lights went out. And something giggled in the hallway.",S('kitchen',cam('mid',None),[A('mom',-1,0,'scared','scared',ry=30),A('me',1,0,'scared','scared',ry=-30)],time='spooky',vignette=.75,flash=1,sfx=['boom','heartbeat'])),
L("We crept closer. Closer. And there, in the big mirror, stood me. Smiling.",S('parlor',cam('wide',None,'push'),[A('me',-1.2,1.2,'creep','scared',ry=20)],[FRM('evil',1.2)],time='spooky',vignette=.65,sfx=['riser'])),
L("Oh! The pigeons counted my reflection! Mystery solved!",S('parlor',cam('mid',None),[A('me',-1.2,.8,'cheer','laugh',ry=30),A('grandma',.2,.8,'cheer','laugh',ry=-10)],[FRM('neutral',1.6)],time='inside',fx='confetti',sfx=['cheer','pop'])),
L("Everybody laughed. But my reflection didn't.",S('parlor',cam('mid',None),[A('me',-1.3,.8,'laugh','laugh',ry=30)],[FRM('neutral',1.4)],time='inside',vignette=.4,sfx=['tick']),post=.3),
L("It just stared at the window. And the pigeons waved at it.",S('street',cam('wide',None),[A('pg',-1.4,.3,'wave','happy',ry=20),A('pg2',1.4,.3,'wave','happy',ry=-20)],time='sunset',vignette=.5,sfx=['pop'])),
L("Then it looked at me. And pointed at the front door.",S('parlor',cam('close',0,'zoom'),[A('me',0,0,'idle','scared')],[FRM('evil',0)],time='spooky',vignette=.65,sfx=['boom'])),
L("Outside, the pigeons started counting again.",S('street',cam('mid',None,'pull'),[A('pg',-1.4,.3,'idle','neutral',ry=30),A('pg2',1.4,.3,'idle','neutral',ry=-30)],[O('house',0,-3.2)],time='night',vignette=.6,sfx=['tick',['tick',.5],['tick',1.0]])),
L("This time they counted six.",S('street',cam('close',0),[A('pg',0,0,'idle','shock')],time='night',vignette=.7,flash=1,sfx=['boom'],big=dict(text='SIX.',color='#e5383b',size=200)),post=.4),
L("So quick! A, cover the mirror? Or B, wave back?",S('parlor',cam('mid',None),[A('me',-1,.6,'shrug','scared',ry=30)],[FRM('evil',1.5)],time='spooky',vignette=.5,sfx=['riser'],big=LIKE("A or B?"))),
])
# ============ M Meme: zoned-out cat
cast={**folk,'me':dict(shirt='#ff5fa2',logo='C',hair='pigtails',hairColor='#e8c15a',skin='light',pants='#3a3f55',shoes='#ffffff'),'cat':dict(kind='cat',voice=V('am_onyx',.9,.85))}
mk('m','2027-01-03T16:00:00Z',dict(format='meme',title="In This Town, The Cat Thinks About NOTHING 🐱 #shorts",topic="Meme: zoned-out cat stares blankly at dinner while family worries; at three A.M. he sprints screaming through the house, then sits perfectly still",mood='silly',twist=4,music_changes=[[4,'chase'],[6,'silly']],
 description="Everyone asks what the cat is thinking. The answer is: nothing. Until 3 A.M. Tag the one in your house who zooms at three!\n\nOriginal animated take on the zoned-out cat meme. Blocky 3D animation and voices made with AI and code.",tags=['shorts','cat meme','zoned out cat','funny cat','cat zoomies','3am zoomies','meme','funny animals','animation','3d animation','in this town','blocky animation'],caption="Nothing. Absolutely nothing. 🐱 Tag your 3AM zoomies cat. #catmeme #zoomies #funnycats #shorts #fyp",cast=cast),[
L("In this town, nobody knows what the cat is thinking. Watch his face.",S('kitchen',cam('close',0,'zoom'),[A('cat',0,0,'sit','neutral',noblink=1)],time='inside',sfx=['pop'])),
L("Mittens? Are you okay?",S('kitchen',cam('mid',None),[A('mom',-1.2,0,'idle','scared',ry=40),A('cat',1.2,.3,'sit','neutral',ry=-40,noblink=1)],time='inside'),who='mom',post=.3),
L("Nothing. Absolutely nothing.",S('kitchen',cam('face',0),[A('cat',0,0,'sit','neutral',noblink=1)],time='inside'),who='cat',pre=.4,post=.7),
L("He's so calm.",S('kitchen',cam('mid',None),[A('baker',-1.2,0,'idle','love',ry=40),A('cat',1.2,.3,'sit','neutral',ry=-40,noblink=1)],time='inside'),who='baker',post=.4),
L("Three A.M.",S('room',cam('wide',None),[A('mom',-1.6,0,'sit','sleepy',ry=30),A('baker',1.6,.2,'sit','sleepy',ry=-30)],time='night',vignette=.5,sfx=['boom'],big=dict(text='3 A.M.',color='#ffd23f',size=200)),post=.2),
L("He screamed and sprinted through the whole house!",S('room',cam('wide',None),[A('cat',0,.5,'run','evil',ry=90,x=[-2,2]),A('mom',-1.8,-.8,'scared','scared',ry=30),A('baker',1.8,-.8,'scared','scared',ry=-30)],time='night',shake=.6,sfx=['whoosh','boom','siren'])),
L("Then he sat down. Perfectly still. And stared at the wall.",S('room',cam('close',0),[A('cat',0,0,'sit','neutral',noblink=1)],time='night',sfx=['tick'])),
L("Tag the one who zooms at three!",S('kitchen',cam('mid',None),[A('mom',-1.2,0,'idle','sleepy',ry=40),A('cat',1.2,.3,'sit','neutral',ry=-40,noblink=1)],time='inside',big=LIKE("TAG YOUR CAT")),post=.4),
])
