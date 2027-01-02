"""Langes Faceless-Video 2027-01-04: 'What If Everyone Forgot You Every Night For 10 Years?' Aufbau: Auftakt = letzte Nacht, Raetsel (warum erinnert sich der Hund, Tinte an Mias Fingern), Zaehler im Bild, Tiefpunkt Jahr drei, Aufloesung + Gag."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat_figuren import *
Y='#ffd23f'; G='#59e08a'; RD='#ff5d6c'; BL='#8fd0ff'
C={**CAST2,'mia':dict(ink=1,skin='tan',hair='bun',hairColor='#c4452e',shirt='#59b56a',pants='#3a4a78',shoes='#ffffff',lash=1,voice=V('af_sky')),
 'mom':{**CAST2['mom'],'voice':V('af_bella')},'hero':{**HERO,'voice':V('am_puck')},'boy':dict(skin='brown',build='kid',hair='short',hairColor='#2a1c18',shirt='#4a8fe8',pants='#5a3820',shoes='#e5453b',voice=V('am_puck',1.18)),
 'gold':dict(skin='light',hair='bun',hairColor='#e6e8f0',glasses=1,lash=1,shirt='#ff8fb0',dress='#ff8fb0',pants='#c8708c',voice=V('af_bella',.92)),'baker':{**CAST2['baker'],'voice':V('am_fenrir')}}
Q=[]
def st(l,r=0,rc=RD): Q.append(dict(l=l,r=r,rt='REMEMBER YOU:',rc=rc))
def X(*l): Q.extend(l)
ch=lambda t,big,col,o,se='rays': L(t,S(se,cam('wide',None,'zoom'),[A('you',-1.95,0,'idle','neutral'),A('dog',1.9,.2,'sit','happy',ry=-20)],[O('calendar',0,-.5,text=o,scale=1.6)],setopt=dict(color=col),sfx=['boom'],flash=1,big=dict(text=big,color=Y,size=150)),pre=.3,post=.5,mood='tell')
NI=dict(time='night'); SP=dict(time='night',vignette=.4)
W=lambda s,a,o=(),m='push',c='wide',**k: S(s,cam(c,None,m),a,o,**k)
F=lambda s,a,c='close',m='push',o=(),**k: S(s,cam(c,0,m),a,o,**k)
# ------------------------------------------------ Auftakt
st('DAY 3,652')
X(
L("It's eleven fifty nine P.M. You're holding your best friend's hand.",W('park',[A('you',-.75,0,'hold','sad'),A('mia',.75,0,'hold','sad',ry=-20)],[O('bench',0,-1.5)],c='mid',**SP,sfx=['heartbeat']),mood='fear'),
L("In sixty seconds, she will forget that you ever existed.",F('park',[A('mia',0,0,'idle',['love','sad'])],**SP,sfx=[['riser',.6]]),mood='sad'),
L("So will your mom. So will your teachers. So will everyone you've ever met.",W('street',[A('mom',-2.2,0,'idle','sleepy'),A('prof',-.75,0,'idle','sleepy'),A('baker',.75,0,'idle','sleepy'),A('kid',2.2,0,'idle','sleepy')],m='pull',**SP,sfx=['tick',['tick',1],['tick',2]]),mood='sad'),
L("This has happened to you three thousand, six hundred and fifty one times.",F('park',[A('you',0,0,'idle','tired')],**SP,big=dict(text='3,651 TIMES',color=RD),sfx=['boom']),mood='tell'),
L("Three. Two. One.",S('void',cam('mid',None,'zoom'),[],[O('clock',0,0,scale=2)],shake=.3,shakedecay=0,sfx=['tick',['tick',.7],['boom',1.4]]),mood='fear',post=.3),
L("Um. Sorry. Do I know you?",F('park',[A('mia',0,0,'shrug','neutral')],**SP,sfx=['wah']),who='mia',mood='tell',post=.3),
L("But tonight, something is different. Because her sketchbook just fell open.",W('park',[A('you',-1.3,0,'idle',['sad','shock'],ry=20),A('mia',1.3,0,'handsup','shock',ry=-20)],[O('sketch',0,.6,y=[1.2,0],rz=[0,200],t0=1.6,dur=.5,ease='in')],c='mid',**SP,sfx=[['thud',2.1],['riser',.5]]),mood='fear'),
L("And what's inside changes everything.",F('park',[A('you',0,0,'freeze','shock',noblink=1)],'face','zoom',**SP,flash=1,sfx=['boom']),mood='fear',post=.3),
L("But to understand it, we have to go back. Ten years. To the morning it all began.",W('space',[A('you',0,1,'fall','scared',scale=[1,.35])],[O('clock',-1.7,0,y=1),O('calendar',1.7,0,y=1)],fx='speed',sfx=['whoosh','riser']),mood='tell'))
# ------------------------------------------------ Tag 1
st('DAY 1')
X(ch("Day one.",'DAY ONE','#ffb44a','1'),
L("You wake up. It's a completely normal Tuesday.",W('room',[A('you',0,0,'cheer','sleepy')],[O('bed',1.2,-1.4)],time='day',sfx=['ding'])),
L("You walk into the kitchen. Good morning, Mom!",W('kitchen',[A('you',-1.5,0,'walk','happy',x=[-2.6,-1.1]),A('mom',1.3,0,'idle','happy',ry=20)],[O('pancake',.35,.2)],c='mid',sfx=['pop']),mood='joy'),
L("Aaah! Who are you?!",F('kitchen',[A('mom',0,0,'handsup','shock',ry=-10)],'close','zoom',shake=.9,flash=1,sfx=['boom','siren']),who='mom',mood='wow'),
L("And then, your own mother throws a pancake at you.",W('kitchen',[A('mom',1.5,0,'punch','angry',ry=-20),A('you',-1.5,0,'handsup',['shock','dead'],faceat=.55)],[O('pancake',0,.5,x=[1.1,-1.4],y=[1.6,1.9],rz=[0,600],t0=.9,dur=.6,ease='lin',scale=.8)],sfx=[['whoosh',.9],['thud',1.5]]),mood='wow'),
L("You laugh. She does not laugh. She's calling the police.",W('kitchen',[A('you',-1.2,0,'laugh',['laugh','scared']),A('mom',1.2,0,'phone','angry',ry=-20,hold=dict(o='phone',scale=.5))],c='mid',sfx=[['siren',2.0]])),
L("So you run to school. But your name isn't on the list.",W('class',[A('prof',-1.2,0,'hold','neutral',hold=dict(o='paper',scale=.55)),A('you',1.3,0,'run','scared',ry=-20,x=[2.8,1.2])],c='mid',sfx=['whoosh'])),
L("I have never seen this child in my entire life.",F('class',[A('prof',0,0,'shrug','neutral')]),who='prof',mood='tell'),
L("Your phone has zero contacts. And in every family photo, there's an empty space.",F('street',[A('you',0,0,'phone','sad',hold=dict(o='phone',scale=.55,text='0'))],'mid',time='sunset',sfx=['wah']),S('room',cam('mid',None),[A('mom',-.9,0,'idle','happy'),A('grandma',1.9,0,'idle','happy')],[O('question',.55,0)],sfx=['pop']),mood='sad'),
L("By evening, you're sitting on a park bench. In the rain. Alone.",W('park',[A('you',0,.2,'sit','cry')],[O('bench',0,-.3)],fx='rain',time='storm',sfx=['wah']),mood='sad'),
L("And then, something licks your hand.",F('park',[A('you',0,0,'sit',['cry','shock'])],'close',fx='rain',time='storm',sfx=[['pop',1.0]]),mood='tell'),
L("It's your dog. Biscuit. And his tail is going completely crazy!",W('park',[A('dog',.9,.2,'jump','laugh',ry=-20),A('you',-.9,0,'handsup','love')],c='mid',fx=['rain','hearts'],time='storm',sfx=['bark',['bark',.8]]),mood='joy'),
L("He knows you. Out of everyone in the whole world, only the dog knows you.",F('park',[A('dog',0,0,'sit','love')],'close',fx='rain',time='storm',sfx=['sparkle']),mood='warm'),
L("But why? Keep that question in your head. You will need it later.",F('rays',[A('you',0,0,'think','think')],'mid',o=[O('question',1.25,0,y=1.6,scale=.8)],setopt=dict(color='#8fa8ff'),sfx=['ding']),mood='sly'))
# ------------------------------------------------ Tag 2
st('DAY 2')
X(ch("Day two.",'DAY TWO','#6fc3ff','2'),
L("New plan. You ring your own doorbell. And you smile.",W('street',[A('you',-.8,0,'idle','happy')],[O('door',.9,-.2,scale=1.25)],c='mid',sfx=['ding',['ding',.5]]),mood='sly'),
L("Hi! I'm your new neighbor!",F('street',[A('hero',0,0,'wave','happy')],'mid',sfx=['pop']),who='hero',mood='joy'),
L("Oh, how lovely! Come in, come in! Do you like pancakes?",F('kitchen',[A('mom',0,0,'cheer','happy')],'mid',sfx=['sparkle']),who='mom',mood='joy'),
L("It works! You have breakfast with your own mother. As a stranger.",W('kitchen',[A('you',-1.1,0,'eat','happy',hold=dict(o='pancake',scale=.5)),A('mom',1.1,0,'idle','happy',ry=-20)],c='mid',sfx=['ding'])),
L("And then, she looks out of the window. And says something that breaks you.",F('kitchen',[A('mom',0,0,'idle',['happy','sad'],look=1)],vignette=.35),mood='sad'),
L("You know, I always wanted to have a kid.",F('kitchen',[A('mom',0,0,'idle','sad')],'face',vignette=.4,sfx=['heartbeat']),who='mom',mood='sad',post=.35),
L("You want to scream, you do! It's me! But you just ask for more syrup.",F('kitchen',[A('you',0,0,'idle',['cry','happy'])],'close'),mood='sad'),
L("All day long, she likes you more and more. You cook. You laugh. You dance.",W('kitchen',[A('you',-1.1,0,'dance','laugh'),A('mom',1.1,0,'dance','laugh',ry=-20)],c='mid',fx='hearts',sfx=['cheer']),mood='joy'),
L("You feel like family.",F('kitchen',[A('mom',0,0,'idle','love')],**NI,sfx=['sparkle']),who='mom',mood='warm'),
L("And then, the clock strikes twelve.",S('void',cam('mid',None,'zoom'),[],[O('clock',0,0,scale=2)],sfx=['tick',['tick',.5],['boom',1.2]]),mood='fear',post=.2),
L("Aaah! Who are you?!",F('kitchen',[A('mom',0,0,'handsup','shock')],'close','zoom',shake=.9,flash=1,time='night',sfx=['boom','siren']),who='mom',mood='wow'),
L("Pancake. Again.",F('kitchen',[A('you',0,0,'freeze','dead')],'close',o=[O('pancake',.15,2,y=3.05,scale=.8,bg=1)],time='night',sfx=['thud']),mood='tell',post=.4),
L("And now you understand the rule. Every night, at midnight, the whole world forgets you.",W('city',[A('you',0,.6,'idle','sad')],m='pull',time='night',big=dict(text='MIDNIGHT = RESET',color=RD),sfx=['boom']),mood='fear'),
L("Everybody resets. Everybody, except you. And, for some reason, the dog.",W('street',[A('you',-1,0,'shrug','neutral'),A('dog',1.2,.2,'sit','happy',ry=-20)],c='mid',**NI,sfx=['pop'])))
# ------------------------------------------------ Woche 1
st('DAY 7')
X(ch("Week one.",'WEEK ONE','#59c97a','7'),
L("At first, it's a nightmare. But then, you realize something.",F('street',[A('you',0,0,'think',['sad','smug'])],'mid',sfx=[['ding',2.2]])),
L("Nobody remembers anything you do.",F('rays',[A('you',0,0,'pointup','evil')],'close','zoom',setopt=dict(color='#59c97a'),sfx=['boom']),mood='sly'),
L("You sing in the middle of the street. Terribly. Gone by midnight.",W('street',[A('you',0,.4,'dance','laugh',hold=dict(o='mic',scale=.5)),A('grandma',-2.1,-.5,'scared','shock'),A('boss',2.1,-.5,'scared','shock')],shake=.3,shakedecay=0,sfx=['wah',['wah',.8]]),mood='joy'),
L("You wear a shower cap and a cape to school. Gone by midnight!",W('class',[A('you',-.9,0,'flex','proud',look_=dict(cape='#b5304a',hat='chef')),A('prof',1.2,0,'idle','shock',ry=-20)],c='mid',sfx=['boing']),mood='joy'),
L("You ask the mayor if you can have his hat. He says no.",W('townhall',[A('you',-1,0,'point','happy'),A('boss',1.1,0,'angry','angry',ry=-20,look_=dict(hat='top'))],c='mid',sfx=['wah'])),
L("The next day, you ask politely. No. With flowers. No. While juggling. No!",W('townhall',[A('you',-1,0,'hold','happy',hold=dict(o='flower',scale=.8)),A('boss',1.1,0,'shrug','angry',ry=-20,look_=dict(hat='top'))],c='mid',sfx=['wah',['wah',1.6],['wah',2.9]],big=dict(text='NO. NO. NO.',color=RD))),
L("On day six, you tell him it's the most beautiful hat in the world. And you get the hat.",W('townhall',[A('you',-1,0,'cheer','proud',look_=dict(hat='top')),A('boss',1.1,0,'idle','love',ry=-20)],c='mid',fx='confetti',sfx=['cheer','ding']),mood='joy'),
L("You're not being forgotten, you think. You have infinite second chances.",F('sky',[A('you',0,0,'fly','laugh',y=.4,look_=dict(hat='top'))],'mid',fx='speed',big=dict(text='INFINITE RETRIES',color=G),sfx=['whoosh','sparkle']),mood='wow'),
L("But there's a price. You can't have a job. Because tomorrow, your boss won't know you.",W('office',[A('boss',1.1,0,'shrug','neutral',ry=-20),A('you',-1.1,0,'idle','sad')],c='mid',sfx=['wah']),mood='tell'),
L("You can't have a home. Because every door is a stranger's door.",W('street',[A('you',0,.5,'walk','sad',x=[-1.4,1.2])],[O('door',-1.8,-.4),O('door',0,-.4,color='#4a8fe8'),O('door',1.8,-.4,color='#59b56a')],time='sunset'),mood='sad'),
L("So you sleep in an old tent, behind the park. Just you, and Biscuit.",W('forest',[A('you',-.9,.3,'sit','tired'),A('dog',.6,.5,'sit','sleepy',ry=-20)],[O('tent',1.5,-1.2,scale=1.3),O('fire',-2.2,.3,scale=.8)],**NI,sfx=['sparkle']),mood='warm'))
# ------------------------------------------------ Monat 1
st('DAY 31')
X(ch("Month one.",'MONTH ONE','#ff8fb0','31'),
L("And then, you meet her. She's sitting in the park. Drawing a pigeon.",W('park',[A('mia',-.9,.1,'sit','happy'),A('pigeon',1.3,.4,'idle','neutral',ry=-20)],[O('bench',-.9,-.5)],sfx=['sparkle']),mood='warm'),
L("The pigeon looks like a potato.",S('plain',cam('mid',None,'zoom'),[],[O('sketch',0,0,what='potato',scale=2.4,ow=70)],setopt=dict(color='#ffe9c8'),sfx=['pop']),mood='sly',post=.35),
L("Nice potato!",F('park',[A('hero',0,0,'point','laugh')],'mid',sfx=['ding']),who='hero',mood='joy'),
L("It's. A. Pigeon.",F('park',[A('mia',0,0,'angry','angry')],'close','zoom',shake=.4,sfx=['boom']),who='mia',mood='angry',post=.3),
L("Terrible start. But luckily, tomorrow, that never happened.",F('park',[A('you',0,0,'shrug','smug')],'mid',sfx=['whoosh']),mood='sly'),
L("The next day, you say, wow, what a beautiful pigeon!",W('park',[A('you',-1,0,'cheer','happy'),A('mia',1.1,0,'hold','neutral',ry=-20,hold=dict(o='sketch',what='potato',scale=.6))],c='mid',sfx=['ding']),mood='joy'),
L("It's a potato.",F('park',[A('mia',0,0,'shrug','neutral')],'close',sfx=['wah']),who='mia',mood='tell',post=.5),
L("On day thirty five, you don't say anything. You just sit down, and draw too. Badly.",W('park',[A('you',-.85,.1,'sit','think'),A('mia',.85,.1,'sit','think',ry=-20)],[O('bench',0,-.5)],c='mid')),
L("She looks at your drawing. And she laughs so hard that she cries.",F('park',[A('mia',0,0,'laugh','laugh')],'mid',fx='sparkle',sfx=['cheer']),mood='joy'),
L("You're weird. I like you. What's your name?",F('park',[A('mia',0,0,'idle','happy')],sfx=['sparkle']),who='mia',mood='warm'),
L("You tell her. And then, she says something strange.",F('park',[A('you',0,0,'idle',['happy','neutral'])],'mid'),mood='tell'),
L("That's funny. I feel like I should know that.",F('park',[A('mia',0,0,'think','think')],vignette=.25,sfx=['riser']),who='mia',mood='tell',post=.3),
L("From that day on, every single morning, you meet Mia for the very first time.",W('park',[A('you',-1.1,0,'wave','happy'),A('mia',1.1,0,'wave','happy',ry=-20)],c='mid',sfx=['ding'],big=dict(text='HI, I\'M MIA!',color=G)),mood='warm'),
L("You learn that she hates raisins. That she's scared of elevators. That she hums when she's happy.",W('city',[A('mia',-1.2,0,'scared','scared'),A('you',-2.6,.1,'laugh','laugh')],[O('elevator',1.4,-.4)],sfx=['ding'])),
L("And you notice one more thing. There's always ink on her fingers.",F('park',[A('mia',0,0,'handsup','happy')],'mid',vignette=.3,sfx=['ding'],big=dict(text='INK?',color=BL)),mood='tell'),
L("Even early in the morning. Before she has drawn anything at all.",F('park',[A('mia',0,0,'idle','sleepy')],'close',time='sunset',vignette=.35,sfx=['riser']),mood='fear'),
L("You never ask her why. You really should have asked.",F('park',[A('you',0,0,'think','think')],'close',vignette=.4,sfx=['heartbeat']),mood='fear',post=.3))
# ------------------------------------------------ Jahr 1
st('DAY 365')
X(ch("Year one.",'YEAR ONE','#b98aff','365'),
L("After one year, you know this town better than it knows itself.",W('street',[A('you',0,.5,'walk','smug',x=[-1.3,1.2]),A('dog',-1.4,.6,'walk','happy',x=[-2.7,-.2])],sfx=['whoosh']),mood='sly'),
L("You know that the mayor sings in his car. Love songs.",W('street',[A('boss',0,-.4,'dance','love',y=.5)],[O('car',0,.2,scale=1.4)],c='mid',fx='hearts',sfx=['wah']),mood='sly'),
L("You know that Mrs. Gold's cat isn't lost. He just likes the neighbors more.",W('yard',[A('cat',-.9,.3,'sit','smug'),A('gold',1.2,0,'handsup','cry',ry=-20)],c='mid',sfx=['wah'])),
L("Because people tell strangers things, that they would never tell a friend.",F('room',[A('baker',0,0,'idle','sad')],time='night',vignette=.3),mood='warm'),
L("And you? You are always a stranger.",F('street',[A('you',0,0,'idle',['sad','think'])],**NI,sfx=['heartbeat']),mood='sad'),
L("So you start to use it. Not for yourself. For them.",F('rays',[A('you',0,0,'pointup','proud')],'mid','zoom',setopt=dict(color='#ffcf3f'),sfx=['boom','sparkle']),mood='joy'),
L("The baker is lonely. And Mrs. Gold always bakes too much cake.",W('kitchen',[A('baker',-1.2,0,'idle','sad'),A('gold',1.2,0,'hold','sad',ry=-20,hold=dict(o='cake',scale=.6))],c='mid',sfx=['pop'])),
L("You introduce them. Three weeks later, they run the bakery together.",W('street',[A('baker',-1.1,.4,'cheer','love'),A('gold',1.1,.4,'cheer','love',ry=-20)],[O('shop',0,-1.2,text='GOLD\'S',scale=1.3)],fx='hearts',sfx=['cheer']),mood='joy'),
L("They have no idea that you did it.",F('street',[A('you',0,0,'idle','proud')],'mid',time='sunset'),mood='warm'),
L("Then there's a little boy, who can't ride a bike. On the first day, he falls.",W('park',[A('boy',.2,.4,'sit','cry')],[O('bike',-1.3,0,rz=70)],sfx=['thud','wah']),mood='sad'),
L("You come back every day. For two weeks. And every day, he asks who you are.",W('park',[A('boy',.1,.2,'sit','scared',y=.55),A('you',-1.4,.1,'strain','happy')],[O('bike',.1,0)],sfx=['pop'])),
L("And then, he rides!",W('park',[A('boy',0,.2,'sit','laugh',y=.55,x=[-2.2,2.2],ease='lin')],[O('bike',0,0,x=[-2.2,2.2],ease='lin')],fx='confetti',sfx=['cheer','whoosh']),mood='wow'),
L("He doesn't remember you. But his legs remember.",F('park',[A('you',0,0,'idle',['happy','shock'])],'close','zoom',big=dict(text='HIS LEGS REMEMBER',color=Y),sfx=['boom']),mood='wow'),
L("Wait. People forget who you are. But they don't forget what you changed.",F('forest',[A('you',0,0,'think','think')],'mid',**SP,sfx=['riser','ding']),mood='fear'),
L("That thought keeps you awake all night.",W('forest',[A('you',-.7,.3,'sit','shock'),A('dog',1,.4,'lie','sleepy',ry=-20)],[O('tent',1.7,-1.2,scale=1.3)],c='wide',**SP,sfx=['heartbeat'])))
# ------------------------------------------------ Jahr 3
st('DAY 1,095')
X(ch("Year three.",'YEAR THREE','#7d8fd0','1095'),
L("It's your mom's birthday. She's eating dinner alone.",W('kitchen',[A('mom',0,0,'sit','sad')],[O('table',1.3,.1)],**SP,sfx=['wah']),mood='sad'),
L("You ring the bell. Hi. Wrong address, I think. But, I have a cake.",W('street',[A('you',-.9,0,'hold','happy',hold=dict(o='cake',scale=.7))],[O('door',1,-.2,scale=1.25)],c='mid',**NI,sfx=['ding']),mood='warm'),
L("For me? How did you know it's my birthday?",F('kitchen',[A('mom',0,0,'scared',['shock','love'])],'mid',**NI,sfx=['sparkle']),who='mom',mood='wow'),
L("Lucky guess.",F('kitchen',[A('hero',0,0,'shrug','cry')],**NI),who='hero',mood='sad',post=.3),
L("She hugs you. And for one second, she holds on a little too long.",W('kitchen',[A('mom',-.72,0,'hug','love'),A('you',.72,0,'hug','cry',ry=-20)],c='mid',**NI,fx='hearts',sfx=['heartbeat']),mood='warm'),
L("I'm sorry. I don't know why I did that.",F('kitchen',[A('mom',0,0,'idle','cry')],**SP),who='mom',mood='sad',post=.35),
L("That night, you can't do it anymore.",F('street',[A('you',0,0,'cry','cry')],'mid',fx='rain',time='storm',sfx=['wah']),mood='sad'),
L("If nobody remembers you, then nobody can miss you. Right?",F('street',[A('you',0,0,'idle','sad')],'close',fx='rain',time='storm',vignette=.4),mood='sad'),
L("So you take Biscuit. And you get on a bus. And you leave.",W('road',[A('you',-2.9,.9,'walk','sad',x=[-3.3,-2.6]),A('dog',-3.9,1,'walk','sad',x=[-4.6,-3.7])],[O('bus',.6,-.4)],**NI,sfx=['whoosh']),mood='sad'))
st('DAY 1,126')
X(L("In the new city, you don't talk to anyone. For one whole month.",W('city',[A('you',0,.5,'walk','tired',x=[-1.5,1.4])],m='pull',time='storm',fx='rain')),
L("It's quiet. It's easy. And it's the worst month of your life.",F('city',[A('you',0,0,'idle','tired')],'close',time='storm',fx='rain',sfx=['heartbeat']),mood='sad'),
L("Then one morning, Biscuit refuses to eat. He just sits there, and stares down the road.",W('road',[A('dog',-.5,.4,'sit','sad',look=1),A('you',-2.1,.1,'idle','shock')],[O('pizza',1.3,.5,scale=.8)],time='sunset',sfx=['wah']),mood='sad'),
L("Toward home.",S('road',cam('close',0,'push'),[A('dog',0,0,'sit','sad',look=1)],time='sunset',vignette=.35,sfx=['sparkle']),mood='warm',post=.4),
L("He doesn't understand curses. But he knows where you belong.",W('road',[A('you',-.75,0,'hug','cry'),A('dog',.95,.1,'sit','love',ry=-20)],c='mid',time='sunset',fx='hearts'),mood='warm'),
L("So you go back.",W('road',[A('you',-.6,.5,'run','happy',x=[-2.4,1.6]),A('dog',.9,.7,'run','laugh',x=[-.9,3.1])],time='day',fx='speed',sfx=['whoosh','cheer']),mood='joy'))
# ------------------------------------------------ Jahr 5
st('DAY 1,826')
X(ch("Year five.",'YEAR FIVE','#ff9a5c','1826'),
L("Now, it's your full time job. The secret helper, that nobody knows.",F('city',[A('you',0,0,'flex','proud',look_=dict(cape='#e5453b'))],'mid',fx='speed',sfx=['boom'],big=dict(text='SECRET HELPER',color=Y)),mood='joy'),
L("You return lost wallets. You fix the broken swing. You carry the heavy bags.",W('street',[A('gold',1.3,0,'cheer','love',ry=-20),A('you',-1,0,'lift','happy',hold=dict(o='box',scale=1))],c='mid',sfx=['ding',['ding',1.3],['ding',2.7]])),
L("You tell the mayor that his joke was funny. It was not funny.",W('townhall',[A('you',-1.1,0,'laugh','laugh'),A('boss',1.1,0,'idle','love',ry=-20)],c='mid',sfx=['cheer']),mood='sly'),
L("It cost you nothing. And he smiled for the entire day.",F('townhall',[A('boss',0,0,'dance','laugh')],'mid',fx='sparkle',sfx=['sparkle']),mood='warm'),
L("And Mia? By now, she has told you the same secret more than a hundred times.",W('park',[A('you',-.85,.1,'sit','happy'),A('mia',.85,.1,'sit','sad',ry=-20)],[O('bench',0,-.5)],c='mid',time='sunset'),mood='warm'),
L("I want to be an artist. But I'm too scared to show anyone.",F('park',[A('mia',0,0,'hold','sad',hold=dict(o='sketch',what='potato',scale=.6))],'mid',time='sunset'),who='mia',mood='sad'),
L("You have tried everything. You're so talented! Nope. Just be brave! Nope.",W('park',[A('you',-1,0,'cheer','happy'),A('mia',1.1,0,'shrug','sad',ry=-20)],c='mid',sfx=[['wah',1.9],['wah',3.6]],big=dict(text='NOPE.',color=RD,t=1.8))),
L("Then one day, you ask a different question. How much for the potato?",F('park',[A('you',0,0,'think','smug')],'mid',sfx=['ding']),mood='sly'),
L("One dollar? You want to pay me? For this?",F('park',[A('mia',0,0,'scared','shock')],'close','zoom',sfx=['boom']),who='mia',mood='wow'),
L("You give her the dollar. At midnight, she forgets you. Like always.",W('park',[A('you',-1,0,'point','love',hold=dict(o='coin',scale=.5)),A('mia',1.2,0,'idle',['love','neutral'],ry=-20)],c='mid',**SP,sfx=[['boom',2.2]]),mood='sad'),
L("But the next morning, there's a dollar bill, taped to her wall.",S('room',cam('mid',None),[A('mia',-1.2,0,'think','think')],[O('sketch',1.1,-.3,y=1.5,what='coin',ws=.9,scale=1.2)],sfx=['sparkle']),mood='wow'),
L("I don't know where I got it. But it makes me feel brave.",F('room',[A('mia',0,0,'idle','proud')],sfx=['sparkle']),who='mia',mood='warm',post=.3))
# ------------------------------------------------ Jahr 7
st('DAY 2,555')
X(ch("Year seven.",'YEAR SEVEN','#e06bb0','2555'),
L("Mia opens her first art show. The whole town is there.",W('stage',[A('mia',0,0,'cheer','laugh'),A('boss',-2.6,.6,'idle','happy'),A('gold',2.6,.6,'cheer','happy')],[O('sketch',-1.35,-.6,y=.9,what='potato',scale=1.1),O('sketch',1.35,-.6,y=.9,what='flower',ws=.7,scale=1.1)],fx='confetti',sfx=['cheer']),mood='joy'),
L("You're standing in the very back. Next to the snacks.",W('room',[A('you',-.6,0,'eat','happy',hold=dict(o='pizza',scale=.45))],[O('table',1.2,0),O('cake',1.2,.1,y=.95,scale=.7)],c='mid',sfx=['pop']),mood='sly'),
L("I want to thank my family. And my teachers. And...",F('stage',[A('mia',0,0,'idle',['happy','think'],hold=dict(o='mic',scale=.5))],'mid'),who='mia',mood='joy',post=.2),
L("She stops. She looks into the crowd.",F('stage',[A('mia',0,0,'freeze','think')],'close',vignette=.4,sfx=['heartbeat']),mood='fear'),
L("I feel like I'm forgetting someone.",F('stage',[A('mia',0,0,'idle','sad')],'face',vignette=.45,sfx=['heartbeat']),who='mia',mood='sad',post=.5),
L("You clap. You clap louder than anybody else.",F('room',[A('you',0,0,'cheer','cry')],'mid',fx='sparkle',sfx=['cheer']),mood='warm'),
L("It's the happiest night of your life. And the saddest. At the same time.",F('street',[A('you',0,0,'idle',['happy','sad'])],'close',**SP),mood='sad'),
L("Back in your tent, you finally ask the question again. Why does the dog remember?",W('forest',[A('you',-.9,.2,'think','think'),A('dog',1.1,.3,'sit','happy',ry=-20)],[O('question',.1,-.4,y=1.5,scale=.8)],**SP,c='mid',sfx=['riser']),mood='fear'),
L("Is it your smell? You take a bath. He knows you. Is it your voice? You don't speak for a week. He knows you.",W('lake',[A('you',-1.1,0,'shrug','tired'),A('dog',1.1,.2,'jump','laugh',ry=-20)],c='mid',sfx=['bark',['bark',2.4],['bark',4.6]])),
L("And then, a little girl walks by. And she solves it in five seconds.",W('park',[A('kid',0,.2,'walk','smug',x=[2.4,.2],ry=-20),A('you',-1.5,0,'idle','shock')],c='mid',sfx=['ding']),mood='sly'),
L("Dogs don't care what your name is. He just knows that you're his.",F('park',[A('kid',0,0,'pointup','proud')],'mid',sfx=['sparkle']),who='kid',mood='warm'),
L("Names live in your head. And your head gets wiped. But the boy's legs. Your mom's hug. The dollar on the wall.",F('rays',[A('you',0,0,'freeze','shock')],'close','zoom',setopt=dict(color='#8f7bff'),sfx=['ding',['ding',2.6],['ding',3.9],['ding',5.0]],big=dict(text='NOT JUST THE HEAD',color=Y)),mood='wow'),
L("What if they're all still in there? Somewhere?",F('city',[A('you',0,0,'idle','shock')],'face',**SP,sfx=['riser']),mood='fear',post=.3))
# ------------------------------------------------ Jahr 10
st('DAY 3,652')
X(ch("Year ten.",'YEAR TEN','#ffcf3f','3652'),
L("It's the last night of the tenth year. You and Mia are sitting under the stars.",W('park',[A('you',-.85,.1,'sit','happy'),A('mia',.85,.1,'sit','happy',ry=-20)],[O('bench',0,-.5)],**NI,m='pull',sfx=['sparkle']),mood='warm'),
L("And you decide to tell her everything. The pancakes. The hat. The ten years.",F('park',[A('you',0,0,'idle','sad')],'mid',**NI),mood='warm'),
L("So at midnight, I'm going to forget you?",F('park',[A('mia',0,0,'scared','sad')],**NI,sfx=['heartbeat']),who='mia',mood='sad'),
L("Yes. Like always.",F('park',[A('hero',0,0,'idle','sad')],**NI),who='hero',mood='sad'),
L("Then why do you keep coming back?",F('park',[A('mia',0,0,'idle','cry')],'face',**SP),who='mia',mood='sad',post=.3),
L("Because every single day, I get to meet my best friend.",F('park',[A('hero',0,0,'idle',['sad','love'])],'face',**SP,sfx=['sparkle']),who='hero',mood='warm',post=.5),
L("She takes your hand. It's eleven fifty nine.",W('park',[A('you',-.75,0,'hold','sad'),A('mia',.75,0,'hold','sad',ry=-20)],[O('bench',0,-1.5)],c='mid',**SP,sfx=['heartbeat',['heartbeat',1.2]]),mood='fear'),
L("Three. Two. One.",S('void',cam('mid',None,'zoom'),[],[O('clock',0,0,scale=2)],shake=.3,shakedecay=0,sfx=['tick',['tick',.7],['boom',1.4]]),mood='fear',post=.3),
L("Um. Sorry. Do I know you?",F('park',[A('mia',0,0,'shrug','neutral')],**SP,sfx=['wah']),who='mia',mood='tell',post=.35),
L("And her sketchbook falls open.",W('park',[A('you',-1.3,0,'idle',['sad','shock']),A('mia',1.3,0,'handsup','shock',ry=-20)],[O('sketch',0,.6,y=[1.2,0],rz=[0,200],t0=.5,dur=.5,ease='in')],c='mid',**SP,sfx=[['thud',1.0]]),mood='fear',post=.3),
L("It's a drawing of a face. A round head. Messy hair. An orange hoodie.",S('plain',cam('mid',None,'push'),[],[O('portrait',0,0,scale=2.2,ow=70)],setopt=dict(color='#e8ddf8'),vignette=.35,sfx=['riser']),mood='fear'),
L("It's you.",F('park',[A('you',0,0,'freeze','shock',noblink=1)],'face','zoom',**SP,flash=1,shake=.5,sfx=['boom']),mood='wow',post=.6),
L("You turn the page. You again. And again. And again.",S('plain',cam('wide',None,'left'),[],[O('portrait',-1.5,0,scale=1.5,face='laugh',ow=60),O('portrait',0,0,scale=1.5,face='sad',ow=60),O('portrait',1.5,0,scale=1.5,face='smug',ow=60)],setopt=dict(color='#e8ddf8'),vignette=.35,sfx=['whoosh',['whoosh',1.2],['whoosh',2.0],['whoosh',2.8]]),mood='wow'),
L("I draw him every night. Right after midnight. I don't know who he is. My hand just knows.",F('park',[A('mia',0,0,'idle','sad')],**SP,sfx=['heartbeat']),who='mia',mood='sad',post=.4),
L("The ink. That's why there was always ink on her fingers.",F('park',[A('you',0,0,'idle',['shock','cry'])],**SP,big=dict(text='THE INK!',color=BL),sfx=['ding','boom']),mood='wow'),
L("She takes you to her studio. And she turns on the light.",W('cellar',[A('mia',.9,0,'point','scared',ry=-20),A('you',-1,0,'idle','scared')],c='mid',time='spooky',sfx=['door',['click',2.3]]),mood='fear',post=.2),
L("Three thousand drawings. Every wall. Every one of them is you.",S('plain',cam('wide',None,'pull'),[A('you',0,1.2,'handsup','shock',scale=.9)],[O('gallery',0,-.6,bg=1)],setopt=dict(color='#ffe3b0'),flash=1,sfx=['boom','sparkle'],big=dict(text='3,000 DRAWINGS',color=Y)),mood='wow',post=.4),
L("Her head forgot you every night. But her hands never did.",F('plain',[A('you',0,0,'idle','cry')],'close',o=[O('gallery',0,-.6,bg=1)],setopt=dict(color='#ffe3b0'),fx='hearts'),mood='warm',post=.3),
L("She looks at you. She looks at the wall. And then she whispers two words.",F('plain',[A('mia',0,0,'scared',['shock','love'])],'close',o=[O('gallery',0,-.6,bg=1)],setopt=dict(color='#ffe3b0'),sfx=['heartbeat',['heartbeat',1.4]]),mood='fear',post=.3),
L("Nice potato.",F('plain',[A('mia',0,0,'idle','love')],'face',o=[O('gallery',0,-.6,bg=1)],setopt=dict(color='#ffe3b0'),sfx=['sparkle']),who='mia',mood='warm',post=.9))
st('DAY 3,653',1,G)
X(L("She remembers.",W('plain',[A('mia',-.74,0,'hug','love'),A('you',.74,0,'hug','cry',ry=-20)],[O('gallery',0,-.6,bg=1)],c='mid',setopt=dict(color='#ffe3b0'),fx=['hearts','confetti'],flash=1,sfx=['cheer','boom'],big=dict(text='SHE REMEMBERS!',color=G)),mood='wow',post=.5),
L("And then, there's a knock at the door. It's the boy with the bike.",W('street',[A('boy',-.6,.2,'wave','happy')],[O('bike',-1.9,0),O('door',1.2,-.2,scale=1.2)],**NI,sfx=['door'])),
L("I don't know you. But my legs brought me here.",F('street',[A('boy',0,0,'shrug','happy')],'mid',**NI,sfx=['sparkle']),who='boy',mood='warm'))
st('DAY 3,653',5,G)
X(L("The baker, with fresh bread. Mrs. Gold, with the cat. The mayor. Still without his hat.",W('street',[A('baker',-2.3,0,'cheer','happy'),A('gold',-.8,0,'cheer','love'),A('boss',.8,0,'wave','happy'),A('cat',2.3,.2,'sit','smug',ry=-20)],**NI,fx='confetti',sfx=['cheer']),mood='joy'),
L("Nobody can explain it. They all just had this feeling. That they had to come here.",W('street',[A('prof',-1.9,0,'shrug','happy'),A('kid',0,.2,'cheer','laugh'),A('grandma',1.9,0,'cheer','love')],**NI,sfx=['sparkle']),mood='warm'),
L("And at the very end of the line, there's your mom. With a plate of pancakes.",W('street',[A('mom',.9,0,'hold','sad',ry=-20,hold=dict(o='pancake',scale=.7)),A('you',-1.1,0,'idle','shock')],c='mid',**NI,sfx=['heartbeat']),mood='warm'),
L("I always make too many. Every morning. For ten years. I think they were for you.",F('street',[A('mom',0,0,'hold','cry',hold=dict(o='pancake',scale=.6))],**SP),who='mom',mood='warm',post=.5),
L("This time, she doesn't throw them.",W('street',[A('mom',-.74,0,'hug','love'),A('you',.74,0,'hug','love',ry=-20)],c='mid',**NI,fx='hearts',sfx=['sparkle','cheer']),mood='warm',post=.5),
L("But is the curse really broken? The next night, you wait. All together. Eleven fifty nine.",W('kitchen',[A('mia',-2,0,'scared','scared'),A('you',-.6,.1,'scared','scared'),A('mom',.9,0,'idle','neutral'),A('dog',2.4,.3,'sit','happy',ry=-20)],**SP,sfx=['tick',['tick',1],['tick',2],['riser',2.4]]),mood='fear'),
L("The clock strikes twelve. You close your eyes.",F('kitchen',[A('you',0,0,'scared','scared')],'close',**SP,sfx=['boom']),mood='fear',post=.6),
L("Aaah! Who are you?!",F('kitchen',[A('mom',0,0,'handsup','shock')],'close','zoom',shake=.9,flash=1,time='night',sfx=['boom','siren']),who='mom',mood='wow',post=.7),
L("Just kidding!",F('kitchen',[A('mom',0,0,'laugh','laugh')],'close',time='inside',sfx=['cheer','ding']),who='mom',mood='joy',post=.5),
L("People can forget your name. But what you did for them stays. Even if they never find out that it was you.",W('park',[A('you',-1.6,0,'wave','happy'),A('mia',0,0,'wave','happy'),A('mom',1.6,0,'wave','happy')],m='pull',time='sunset',fx='sparkle',sfx=['sparkle']),mood='warm',post=.3),
L("So who is your Mia? Someone changed your life, and has no idea. Tell them. Before midnight.",F('park',[A('you',0,0,'point','happy')],'mid',time='sunset',big=dict(text='WHO IS YOUR MIA?',color=Y),sfx=['ding']),mood='warm',post=.3),
L("And Biscuit? Biscuit knew the whole time.",F('park',[A('dog',0,0,'sit','smug')],'close','zoom',time='sunset',sfx=['bark']),mood='sly',post=1.3))
X2=[]; hud=None
for q in Q:
    if 'say' not in q: hud=q; continue
    for s in q['shots']: s['hud']=hud
    X2.append(q)
ix=lambda t,n=0: [i for i,l in enumerate(X2) if l['say'].startswith(t)][n]
save('2027-01-04_fl_long',dict(engine='flat',series='faceless',format='long',narrator=dict(voice='am_michael',pitch=1.0),chapter0='One minute to midnight',
 title="What If Everyone FORGOT You Every Night For 10 Years?",topic="Long what-if: every midnight the whole world forgets you, only the dog knows you; you secretly help the town for ten years; Mia draws your face every night without knowing why; 'nice potato' callback, pancake mom",
 mood='spooky',twist=ix("It's you."),thumb=dict(text='WHO ARE YOU?!',shot=S('kitchen',cam('mid',None),[A('you',-1.15,0,'shrug','cry',noblink=1),A('mom',1.15,0,'point','shock',ry=-20,noblink=1)])),
 music_changes=[[ix('Day one.'),'silly'],[ix('So you run to school'),'chase'],[ix('By evening'),'sweet'],[ix('Day two.'),'silly'],[ix('And then, she looks'),'sweet'],[ix('And then, the clock'),'spooky'],[ix('Week one.'),'silly'],[ix("But there's a price"),'sweet'],[ix('Month one.'),'silly'],[ix('And you notice one more'),'spooky'],[ix('Year one.'),'silly'],[ix('And you? You are'),'sweet'],[ix('Wait. People'),'spooky'],[ix('Year three.'),'sweet'],[ix('So you go back'),'chase'],[ix('Year five.'),'silly'],[ix('And Mia? By now'),'sweet'],[ix('Year seven.'),'silly'],[ix('She stops.'),'sweet'],[ix('Back in your tent'),'spooky'],[ix('Year ten.'),'sweet'],[ix('And her sketchbook'),'spooky'],[ix('She remembers.'),'sweet'],[ix('But is the curse'),'spooky'],[ix('Just kidding'),'silly'],[ix('People can forget your'),'sweet']],
 silence=[ix('Three. Two. One.'),ix('Three. Two. One.',1),ix("It's you."),ix('Nice potato.'),ix('The clock strikes twelve. You')],publish_at='2027-01-04T19:00:00Z',
 description="""Every night, at midnight, the whole world forgets you. Your mom. Your teachers. Your best friend. Everyone, except the dog.

What would you do with 3,652 first days? This is the story of ten years, two thousand pancakes, one terrible drawing of a pigeon, and a girl with ink on her fingers.

Who is your Mia? Tell me in the comments.

{CHAPTERS}

Original story and animation. Made with code and AI voices.""",
 tags=['what if','what if you','what if everyone forgot you','animated story','animation','story','storytime','plot twist','emotional story','thought experiment','time story','best friend','funny story','cartoon','2d animation'],caption="Every night, everyone forgets you. For ten years.",cast=C),X2)
print(len(X2),'Zeilen',sum(len(l['say'].split()) for l in X2),'Woerter')
