"""Stories vom 2026-12-29 (A: Hund muss getippt werden, Hunde besitzen die Stadt; B: Schatten fuettern, Omas Schatten im Leuchtturm; C: lauteste Gaehnen bestimmt Schlaf, Megafon-Trick, Mond)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
D='2026-12-29'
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
# ================= A: tip your dog (silly, Tier)
me=dict(shirt='#ff9f1c',logo='T',hair='short',hairColor='#3a2415',skin='brown',pants='#2b6cb0',shoes='#ffffff')
cast=vo({**folk,'me':me,'dog':dict(kind='dog'),'boss':dict(shirt='#1f3a5f',pants='#1f3a5f',tie='#ffd23f',hair='sides',hairColor='#8a8f9c',skin='light',belly=1,voice=V('am_fenrir',.95,1.0))})
BAG=lambda x,z,s=1: O('moneybag',x,z,scale=s)
mk('a',dict(title="In This Town, You Must Tip Your Dog 🐶 #shorts",topic="You must tip your dog after every walk; every dog sits outside a shop because they are the landlords; Biscuit owns the street; contract says dogs report to a cat",mood='silly',twist=10,music_changes=[[6,'chase'],[10,'silly'],[19,'spooky']],silence=[9],
 description="In this town, you must tip your dog after every walk. I thought my dog was just burying coins. Then he bought the bank. Would you keep tipping him, or switch to the cat?"+END,
 tags=TAGS_F,caption="My dog just bought the bank. And now I owe him a tip. 🐶 Would you TIP the dog or TIP the cat?"+HT+" #funny",cast=cast),[
L("My dog just bought the bank. And now I owe him a tip.",S('bank',cam('wide',None,'push'),[A('boss',-1.8,-.4,'point','shock',ry=40),A('dog',1.4,.5,'sit','smug',ry=-30,scale=1.1),A('me',-.2,1.2,'handsup','shock')],[BAG(2.4,-1.5),BAG(-2.6,-1.6,.8)],sfx=['ding','pop'])),
L("In this town, you must tip your dog after every walk.",S('street',cam('wide',None),[A('me',-1.4,0,'point','happy',ry=50),A('dog',1.4,.3,'sit','smug',ry=-50)],[O('coin',-.1,.8,y=.5,scale=.5)],time='day',sfx=[['ding',.3]])),
L("One coin per walk. Two if he sniffs something nice.",S('park',cam('mid',None),[A('me',-1.1,0,'walk','happy',ry=70),A('dog',1.1,.2,'walk','happy',ry=70)],[O('tree',2.6,-3)],time='day'),S('park',cam('close',1,'zoom'),[A('dog',0,0,'sit','smug')],[O('coin',.8,.8,y=.5,scale=.5)],time='day',sfx=['ding'])),
L("Everyone tips. The baker pays her dog in sausages.",S('street',cam('mid',None),[A('baker',-1.4,0,'hold','happy',ry=60,hold=dict(o='food',scale=.5,y=1.0,z=1.1)),A('dog',1.3,.3,'sit','laugh',ry=-60)],time='day',sfx=['pop'])),
L("I'm eleven. My whole allowance goes to Biscuit.",S('room',cam('mid',0),[A('me',0,.2,'point','sad')],[BAG(2.2,-1.2,.7)],time='inside',sfx=[['wah',.5]])),
L("He never spends it. He buries it. Behind the old oak.",S('park',cam('wide',None),[A('dog',-1.2,.4,'idle','smug',ry=50),A('me',1.6,.6,'idle','neutral',ry=-40)],[O('tree',-2.2,-3),BAG(-.2,-1.2,.6)],time='day',sfx=['thud'])),
L("Funny thing. Every dog in town sits outside a shop all day.",S('street',cam('wide',None,'left'),[A('dog',-2,.5,'sit','smug'),A('dog',0,.5,'sit','smug'),A('dog',2,.5,'sit','smug')],[O('shop',-2,-3,text='CAFE'),O('shop',0,-3.4,text='TOYS'),O('shop',2.2,-3,text='PIZZA')],time='day')),
L("I figured they were waiting for their owners.",S('street',cam('mid',0),[A('me',0,.2,'idle','neutral')],[O('shop',2.2,-3,text='PIZZA')],time='day')),
L("Then Biscuit dragged a moneybag straight into the bank.",S('bank',cam('mid',None,'push'),[A('dog',-1,.2,'walk','happy',ry=90,x=[-1.8,0]),A('boss',1.5,-.4,'idle','shock',ry=-50)],[BAG(0,-1.6,.9)],sfx=['thud'])),
L("The manager bowed. He said, welcome back, boss.",S('bank',cam('mid',None),[A('boss',-1.1,0,'wave','happy',ry=60),A('dog',1.2,.3,'sit','smug',ry=-60,scale=1.1)],time='day',sfx=['ding']),who='boss',post=.3),
L("Those dogs weren't waiting. They were collecting rent.",S('street',cam('wide',None,'pull'),[A('dog',-2,.5,'sit','evil'),A('dog',0,.5,'sit','evil'),A('dog',2,.5,'sit','evil')],[O('shop',-2,-3,text='CAFE'),O('shop',0,-3.4,text='TOYS'),O('shop',2.2,-3,text='PIZZA')],time='day',flash=1,sfx=['boom','pop'],big=dict(text='RENT!',color='#ffd23f'))),
L("Biscuit owned my street. My house too.",S('street',cam('mid',0),[A('me',0,.4,'handsup','shock')],[O('house',-3.6,-4),O('house',3.6,-4)],time='day',sfx=[['riser',.1]])),
L("I'd been paying rent in dog treats the whole time.",S('room',cam('mid',0),[A('me',0,.2,'hold','sad',hold=dict(o='food',scale=.5,y=1.0,z=1.1))],time='inside',sfx=[['wah',.5]])),
L("Biscuit wore a tiny tie. He had a tiny desk. He slid me a paper.",S('bank',cam('close',0),[A('dog',0,0,'sit','smug',scale=1.2)],[O('table',0,.8,scale=.7)],time='inside',sfx=['pop'])),
L("Rent is due. Two coins and a belly rub.",S('bank',cam('mid',None),[A('me',-1.2,0,'point','shock',ry=50),A('dog',1.2,.3,'sit','evil',ry=-50)],sfx=['ding']),post=.2),
L("I yelled, that's not fair! He barked once. The whole street barked back.",S('street',cam('wide',None,'pull'),[A('me',0,1.2,'handsup','scared',ry=0),A('dog',-2,-.4,'sit','angry'),A('dog',-.6,-.8,'sit','angry'),A('dog',1,-.6,'sit','angry'),A('dog',2.4,-.3,'sit','angry')],time='day',shake=.4,sfx=['thud','boom'])),
L("So I made a deal. I'd become his full time walker.",S('park',cam('mid',None),[A('me',-1,0,'walk','happy',ry=70),A('dog',1.1,.2,'walk','smug',ry=70)],[O('tree',2.6,-3)],time='sunset',fx='hearts',fxat=[0,2,0])),
L("He tipped me. One coin. Finally, I understood the pain.",S('park',cam('close',0),[A('me',0,0,'hold','sad',hold=dict(o='coin',scale=.5,y=1.0,z=1.1))],time='sunset',sfx=['ding',['wah',.6]])),
L("Honestly? Best job ever. He even gave me a raise.",S('park',cam('wide',None,'pull'),[A('me',-1.2,0,'cheer','laugh'),A('dog',1.2,.3,'jump','happy')],time='sunset',fx='confetti',sfx=['cheer'])),
L("Then I read the contract's last line. All dogs report to the cat.",S('bank',cam('close',0),[A('me',0,.2,'hold','shock',hold=dict(o='gift',scale=.5,y=.95,z=1.1))],time='inside',vignette=.4,sfx=[['riser',.1]]),post=.4),
L("Something small and fluffy was watching from the roof. It said, meow.",S('street',cam('far',None,'rise',d=15,rise=3),[A('me',0,.4,'scared','shock',ry=180),A('dog',1.8,.6,'sit','scared',ry=180)],[O('float_text',0,-4,text='MEOW',y=5,size=1.6)],time='night',vignette=.5,shake=.2,sfx=['boom',['riser',.2]]),post=.5),
L("Quick question. Would you tip the dog, or the cat?",S('street',cam('mid',0),[A('me',0,.4,'point','smug'),A('dog',1.5,.6,'sit','smug',ry=-30)],time='night',sfx=['pop'],big=dict(text="Like if you'd tip!",color='#ffd23f',size=100,y=330))),
])
# ================= B: feed your shadow (spooky)
me=dict(shirt='#e63946',logo='S',hair='long',hairColor='#2a1c18',lash=1,skin='light',pants='#2b2d42',shoes='#ffffff')
SH='#1c1826'
shad=dict(skin='#2a2438',shirt=SH,pants=SH,shoes=SH,hair='long',hairColor=SH,voice=V('am_onyx',.8,.9),lash=1)
shad2=dict(skin='#3a3450',shirt='#241f32',pants='#241f32',shoes='#241f32',hair='bun',hairColor='#241f32',voice=V('af_bella',.85,.9))
cast=vo({**folk,'me':me,'sh':shad,'sg':shad2})
CK=lambda x,z: O('food',x,z,scale=.4,color='#c98a4b')
mk('b',dict(title="In This Town, You Must Feed Your Shadow 🌙 #shorts",topic="Everyone feeds their shadow a cookie at sunset; grandma has no shadow; shadows leave when you are lonely; grandma's shadow waits in the lighthouse; an ownerless shadow knocks",mood='spooky',twist=10,music_changes=[[7,'spooky'],[10,'sweet'],[16,'silly'],[18,'spooky']],silence=[9],
 description="In this town, you must feed your shadow a cookie at sunset. Last night mine stood up and walked away. I followed it to the old lighthouse. Would you feed the stranger at the window, or lock it?"+END,
 tags=TAGS_S,caption="My shadow just walked off. And it took my pillow. 🌙 Would you FEED the stranger or LOCK the window?"+HT+" #scarystory",cast=cast),[
L("My shadow just walked away. And it took my pillow.",S('room',cam('wide',None,'push'),[A('me',-1.4,.6,'sit','scared',y=.75,ry=30),A('sh',1.8,-.4,'walk','happy',ry=-70)],[O('bed',-1.4,-.2)],time='night',vignette=.5,sfx=[['riser',.2],'pop'])),
L("In this town, you must feed your shadow a cookie at sunset.",S('street',cam('wide',None),[A('baker',-1.7,0,'hold','happy',ry=40,hold=dict(o='food',scale=.45,y=.95,z=1.1)),A('girl',1.7,0,'point','happy',ry=-40)],time='sunset',sfx=[['ding',.3]])),
L("Drop a cookie on the ground. Your shadow eats it. Nobody knows how.",S('park',cam('mid',None),[A('me',0,.4,'point','neutral',ry=0)],[CK(1.1,.9)],time='sunset',sfx=['pop'])),
L("Skip it, and your shadow sulks. It stretches. It droops.",S('street',cam('mid',None),[A('runner',-.8,0,'sit','sad',ry=40),A('sg',1.3,-.3,'sit','sad',ry=-40,scale=.7)],time='sunset',sfx=[['wah',.4]])),
L("Everyone has a shadow. Except my grandma.",S('street',cam('mid',0),[A('grandma',0,0,'idle','neutral')],time='sunset',vignette=.35,sfx=[['riser',.1]])),
L("I asked why. She said, long story. Eat your cookie.",S('kitchen',cam('mid',None),[A('grandma',-1.2,0,'point','sad',ry=50),A('me',1.2,0,'idle','neutral',ry=-50)],[O('table',0,-1.2)],time='inside')),
L("I'm nine. I never miss a cookie. Chocolate chip, every sunset.",S('park',cam('close',0),[A('me',0,0,'eat','happy')],time='sunset',sfx=['pop'])),
L("Last night, my shadow stood up. It was taller than me.",S('room',cam('wide',0,'pull'),[A('me',-1.3,.5,'sit','shock',y=.75),A('sh',1.3,-.5,'idle','happy',scale=1.3,ry=-30)],[O('bed',-1.3,-.2)],time='night',vignette=.5,sfx=['boom'])),
L("It waved, then walked out the window. I followed, in my pajamas.",S('street',cam('wide',None,'left'),[A('sh',-1.4,0,'walk','happy',ry=90,x=[-2,1.4]),A('me',-2.4,.4,'creep','scared',ry=90,x=[-2.8,.4])],time='night',vignette=.45,sfx=['whoosh'])),
L("It led me to the old lighthouse at the edge of town.",S('sky',cam('far',None,'rise',d=15,rise=2),[A('sh',-1,0,'walk','happy',ry=90),A('me',.3,.3,'creep','scared',ry=90)],[O('house',2.6,-6,scale=1.6),O('lamp',2.6,-3,scale=1.4)],time='night',vignette=.45)),
L("Inside waited a second shadow. Smaller. Very old. Very sad.",S('room',cam('mid',None),[A('sg',0,0,'sit','sad',scale=.7,y=.4),A('sh',-1.9,.3,'point','happy',ry=60,scale=1.1)],time='night',vignette=.5,sfx=[['riser',.1]]),post=.3),
L("It was grandma's. She stopped feeding it the day grandpa left.",S('room',cam('close',0,'zoom'),[A('sg',0,0,'idle','sad',scale=.9)],time='night',vignette=.45,sfx=['sparkle'])),
L("Shadows don't leave when they're hungry. They leave when you're lonely.",S('room',cam('mid',0),[A('me',0,.2,'idle','shock')],time='night')),
L("Mine wasn't skipping dinner. It was sharing my cookies with hers.",S('room',cam('mid',None),[A('sh',-1.2,0,'hold','happy',ry=60,hold=dict(o='food',scale=.45,y=.95,z=1.1)),A('sg',1.3,.1,'sit','happy',ry=-60,scale=.7,y=.3)],time='night',sfx=['pop'])),
L("I carried her shadow home, gently, like a sleepy cat.",S('street',cam('wide',None,'left'),[A('me',-1,0,'hold','happy',ry=90,x=[-2,1.6],hold=dict(o='gift',scale=.6,y=.95,z=1.1))],time='night',fx='sparkle',sfx=['whoosh'])),
L("Grandma opened the door. Her shadow dropped down and hugged her feet.",S('kitchen',cam('mid',None),[A('grandma',0,0,'cry','love'),A('sg',.3,.9,'hug','happy',scale=.6,y=.3)],time='inside',fx='hearts',fxat=[0,2,0],sfx=['sparkle'])),
L("She baked a whole tray. Three shadows, one table, nine cookies.",S('kitchen',cam('wide',None),[A('grandma',-1.7,0,'cheer','laugh'),A('me',.1,0,'eat','happy'),A('sh',1.9,0,'eat','happy',ry=-30)],[O('table',0,-1.3)],time='inside',fx='confetti',sfx=['cheer'])),
L("Honestly? Best sunset ever.",S('park',cam('far',None,'pull',d=15),[A('me',-1,0,'cheer','happy'),A('grandma',1,0,'cheer','happy')],time='sunset',fx='hearts',fxat=[0,2,0])),
L("Then my shadow pointed at the window. Another shadow stood outside.",S('kitchen',cam('mid',None),[A('sh',-1.3,0,'point','scared',ry=60),A('me',.3,.3,'scared','scared'),A('grandma',1.7,0,'scared','shock',ry=-40)],time='night',vignette=.5,sfx=['boom',['riser',.2]])),
L("It had no owner. And it looked very, very hungry.",S('street',cam('close',0,'zoom'),[A('sh',0,0,'idle','evil',scale=1.2)],time='night',vignette=.6,sfx=['heartbeat']),post=.4),
L("It slid one finger down the glass. Two cookies, it mouthed.",S('kitchen',cam('face',0),[A('me',0,0,'freeze','scared')],time='night',vignette=.6,sfx=[['pop',.3]]),post=.3),
L("Would you feed it? Or lock the window?",S('kitchen',cam('mid',None),[A('me',-1,0,'hold','scared',ry=40,hold=dict(o='food',scale=.45,y=.95,z=1.1)),A('sh',1.2,0,'point','scared',ry=-40)],time='night',vignette=.5,big=dict(text="Like if you'd feed!",color='#ffd23f',size=100,y=330))),
])
# ================= C: loudest yawn (silly, mix)
me=dict(shirt='#7b2cbf',logo='Y',hair='pigtails',hairColor='#c9682c',lash=1,skin='tan',pants='#ffd23f',shoes='#ffffff')
mayor=dict(shirt='#2a9d8f',pants='#264653',hat='top',skin='light',tie='#e76f51',belly=1,stache='#3a2a1a',voice=V('am_fenrir',.9,.95))
cast=vo({**folk,'me':me,'mayor':mayor})
MEGA=dict(o='megaphone',scale=.6,y=.95,z=1.1)
mk('c',dict(title="In This Town, The Loudest Yawn Picks Bedtime 😴 #shorts",topic="Whoever yawns loudest decides when the whole town falls asleep; the mayor cheated with a megaphone for seven years; the narrator's real yawn puts the town to sleep and the moon yawns back",mood='silly',twist=10,music_changes=[[6,'chase'],[10,'silly'],[18,'spooky']],silence=[9],
 description="In this town, whoever yawns loudest decides when everyone falls asleep. The mayor has won seven years in a row. Then I found his secret. Would you wake the town, or let it sleep?"+END,
 tags=TAGS_F,caption="I yawned once. My whole town fell asleep. At noon. 😴 Would you WAKE them or let them SLEEP?"+HT+" #funny",cast=cast),[
L("I yawned once, and my whole town fell asleep. At noon.",S('street',cam('wide',None,'pull'),[A('me',0,1.2,'idle','shock'),A('baker',-2.2,-.6,'lie','sleepy'),A('teacher',-.8,-1.4,'lie','sleepy'),A('runner',1,-.6,'lie','sleepy'),A('bully',2.4,-1.2,'lie','sleepy')],time='day',sfx=['pop',['riser',.4]])),
L("In this town, whoever yawns loudest decides when everyone falls asleep.",S('townhall',cam('wide',None),[A('baker',-1.8,0,'point','sleepy',ry=40),A('teacher',1.8,0,'point','sleepy',ry=-40)],time='sunset',sfx=[['ding',.3]])),
L("Every night, it's a contest. The square fills with yawners.",S('townhall',cam('wide',None,'left'),[A('baker',-2,0,'idle','sleepy'),A('girl',-.7,0,'idle','sleepy'),A('runner',.7,0,'idle','sleepy'),A('grandma',2,0,'idle','sleepy')],time='sunset',sfx=['pop'])),
L("Grandma does a tiny squeak. The baker does a big roar.",S('townhall',cam('mid',None),[A('grandma',-1.2,0,'idle','sleepy',ry=50),A('baker',1.3,0,'cheer','laugh',ry=-50)],time='sunset',sfx=['pop','boom'])),
L("But Mayor Moss always wins. Seven years in a row.",S('townhall',cam('mid',0),[A('mayor',0,0,'hold','smug',hold=MEGA)],time='sunset',sfx=['cheer'])),
L("His yawn is so loud, windows rattle. The clouds duck.",S('townhall',cam('low',0,'push'),[A('mayor',0,0,'hold','laugh',hold=MEGA)],[O('house',-3.4,-4),O('house',3.4,-4)],time='sunset',shake=.4,sfx=['boom'])),
L("He always picks eight p.m. No fun. No midnight snacks.",S('room',cam('mid',0),[A('me',0,.2,'sit','sad',y=.75)],[O('bed',0,.4),O('clock',-2.4,-4.6,y=5.4)],time='inside',sfx=[['wah',.5]])),
L("I'm ten. I've never stayed up past eight. Not once.",S('room',cam('close',0),[A('me',0,0,'idle','sleepy')],time='inside')),
L("So I practiced. In the bathtub. Into pillows. Into soup.",S('kitchen',cam('mid',0),[A('me',0,.2,'idle','laugh')],[O('food',1.8,-.8,scale=.9)],time='inside',sfx=['pop',['boom',.8]])),
L("Contest day. I climbed the stage. The mayor smirked and yawned first.",S('townhall',cam('wide',None),[A('me',-1.7,.4,'idle','neutral',ry=40),A('mayor',1.5,0,'hold','smug',ry=-40,hold=MEGA)],time='sunset',sfx=['boom']),post=.3),
L("Wait. His yawn had a little squeak. It came from the megaphone.",S('townhall',cam('close',0,'zoom'),[A('mayor',0,0,'hold','shock',hold=MEGA)],time='sunset',vignette=.35,sfx=['ding','pop'],big=dict(text='CHEATER!',color='#ff5a3c'))),
L("Seven years of champion yawns. All of them, amplified.",S('townhall',cam('wide',None,'pull'),[A('baker',-2,-.6,'point','angry',ry=30),A('teacher',-.7,-1,'point','angry',ry=15),A('mayor',1.5,.4,'hold','scared',ry=-30,hold=MEGA)],time='sunset',sfx=['boom'])),
L("I had no megaphone. Only a very sleepy afternoon.",S('townhall',cam('mid',0),[A('me',0,.3,'idle','sleepy')],time='sunset')),
L("So I did the honest thing. I yawned. A real one.",S('townhall',cam('face',0,'zoom'),[A('me',0,0,'laugh','sleepy')],time='sunset',sfx=[['riser',.1]]),post=.3),
L("It started small. It grew. The flags drooped. The moon rolled over.",S('park',cam('mid',0,'rise',rise=1.5),[A('me',0,.3,'idle','sleepy')],time='sunset',vignette=.4,shake=.3,sfx=['whoosh','boom'])),
L("Everyone fell asleep. Mid-sentence. Mid-bite. Mid-everything.",S('townhall',cam('wide',None,'pull'),[A('baker',-2.2,-.6,'lie','sleepy'),A('teacher',-.8,-1.4,'lie','sleepy'),A('girl',.6,-.6,'lie','sleepy'),A('mayor',2.1,-1,'lie','sleepy')],time='night',sfx=['thud','thud'])),
L("Even the mayor. His megaphone rolled away, still yawning by itself.",S('townhall',cam('mid',None),[A('mayor',-1.3,0,'lie','sleepy')],[O('megaphone',1.4,.8,y=.3,rz=[0,20])],time='night',sfx=[['boom',.3]])),
L("I was the only one awake. For once, bedtime was mine.",S('park',cam('mid',0),[A('me',0,.3,'cheer','happy')],time='night',fx='sparkle',sfx=['sparkle'])),
L("I picked midnight snacks. I ate a cake. Then another cake.",S('kitchen',cam('mid',0),[A('me',0,.2,'eat','laugh')],[O('cake',1.8,-.6),O('cake',-1.8,-.6)],time='inside',fx='hearts',fxat=[0,2,0],sfx=['pop','pop'])),
L("Then I heard it. A huge, slow yawn. From the sky.",S('park',cam('mid',0,'pull'),[A('me',0,.3,'idle','scared')],[O('float_text',0,-4,text='YAAAWN',y=4.5,size=1.6)],time='night',vignette=.5,shake=.3,sfx=['boom',['riser',.2]]),post=.4),
L("The moon opened its mouth and said, thanks. I've been waiting seven years.",S('park',cam('close',0,'zoom'),[A('me',0,0,'idle','shock')],[O('float_text',0,-3,text='THANKS!',y=3.2,size=1.5)],time='night',vignette=.45,sfx=['boom']),post=.4),
L("Would you wake the town, or let the moon sleep first?",S('park',cam('mid',0),[A('me',0,.3,'point','smug')],time='night',sfx=['pop'],big=dict(text="Like if you'd wake!",color='#ffd23f',size=100,y=330))),
])
