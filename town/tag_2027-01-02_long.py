"""Langes Video 2027-01-02 (16:9, ab 8 Min): 7 Naechte in der Stadt, in der Tiere die Regeln machen. Aufbau: kalter Einstieg, 7 Kapitel, jede Nacht ein Gegenstand, Regel 7 als offene Frage, Wendung, Teil-2-Haken."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import *
V=lambda v,p=1.0,s=1.0: dict(voice=v,pitch=p,speed=s)
RED='#d62839'
me=dict(shirt='#ffcf3f',logo='S',hair='short',hairColor='#5a3320',skin='tan',pants='#2f6fd6',shoes='#ffffff')
aunt=dict(shirt='#5b3f8c',pants='#3a2f5c',dress='#5b3f8c',hair='long',hairColor='#dfe3ea',skin='light',lash=1)
cast={**folk,'me':me,'mom':{**folk['mom'],'voice':V('af_bella',1.0,1.05)},
 'dog':dict(kind='dog',color='#8a5a34',scarf=RED,voice=V('am_fenrir',.9,.95)),'dogn':dict(kind='dog',color='#8a5a34',voice=V('am_fenrir',.9,.95)),'d2':dict(kind='dog'),'d3':dict(kind='dog',color='#5c6070'),'d4':dict(kind='dog',color='#f0e6d6',color2='#c9b79c'),
 'cat':dict(kind='cat',color='#3a3f4c',color2='#c9ced8',voice=V('am_onyx',.95,.95)),'goose':dict(kind='goose',hat='top'),'goosen':dict(kind='goose'),'gaunt':dict(kind='goose',hat='top',glasses=1,scarf=RED),
 'p1':dict(kind='pigeon'),'p2':dict(kind='pigeon',color='#a7afc2'),'hare':dict(kind='hare',voice=V('am_puck',1.08,1.05)),'owl':dict(kind='owl',voice=V('am_onyx',.85,.85)),'cow':dict(kind='cow'),
 'aunt':{**aunt,'hat':'top','glasses':1,'tie':RED},'aunt0':aunt,'olive':{**aunt,'dress':'#ff8fb6','shirt':'#ff8fb6','pants':'#ff8fb6','voice':V('bf_emma',1.0,1.0)},
 'a1':{**aunt,'hat':'top','glasses':1,'hairColor':'#7a3b22','skin':'tan','tie':RED},'a2':{**aunt,'hat':'top','glasses':1,'hairColor':'#2a1c18','skin':'dark','tie':RED},'a3':{**aunt,'hat':'top','glasses':1,'hair':'bun','hairColor':'#e8a33d','tie':RED}}
N=dict(time='night',vignette=.35); SP=dict(time='spooky',vignette=.45)
yard=lambda c,a,o=(),**k: S('yard',c,a,o,**{**N,**k})
par=lambda c,a,o=(),**k: S('parlor',c,a,o,**{'time':'night',**k})
CH=lambda x=0,z=-1.0,**k: O('chair',x,z,color='#3f8f5a',scale=1.25,**k)
FR=lambda who='aunt',x=0,f='neutral',**k: O('frame',x,-4.6,y=4.1,who=who,face=f,scale=1.15,**k)
night=lambda n,s,t='night': L(f"Night {['one','two','three','four','five','six','seven'][n-1]}.",S(s,cam('far',None,'push'),[A('me',0,2.2,'idle','neutral',ry=180)],time=t,vignette=.55,sfx=['boom'],big=dict(text=f'NIGHT {n}',color='#ffd23f',size=210,y=300)),pre=.35,post=.55)
hold=lambda o,s=.6,y=1.25: dict(o=o,scale=s,y=y,z=1.12)
X=[
L("In this town, the animals make the rules. And I just broke rule number seven!",yard(cam('wide',None,'zoom'),[A('me',0,1.6,'handsup','scared'),A('dog',-3.4,0,'sit','angry',ry=35),A('cat',-1.9,-1,'sit','angry',ry=20),A('goose',1.9,-1,'idle','angry',ry=-20),A('hare',3.4,0,'sit','angry',ry=-35)],**SP,sfx=['boom','riser'],shake=.6,big=dict(text='RULE 7',size=130))),
L("Seven nights. Seven rules. Break one, and you never go home.",yard(cam('close',0),[A('me',0,0,'scared','scared')],**SP,sfx=['heartbeat',['heartbeat',1.2]])),
L("I had no idea. I thought I was just visiting my aunt.",S('street',cam('mid',0),[A('me',0,0,'idle','happy')],[O('suitcase',-1.5,.2)],time='day',sfx=['ding']),post=.3),
L("It started with a text from Mom.",S('room',cam('close',0),[A('me',0,0,'phone','neutral',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],time='inside',sfx=['ding'])),
L("Pack a bag. You're staying with Aunt Olive for a week.",S('room',cam('wide',None),[A('me',.6,0,'hold','shock',ry=-15,hold=hold('phone',.6))],[O('bed',-2.6,-1.2),O('suitcase',2.6,.2)],time='inside')),
L("Weird. I'd never heard of an Aunt Olive.",S('room',cam('close',0,'zoom'),[A('me',0,0,'shrug','neutral')],time='inside',sfx=['pop'])),
L("The bus dropped me off at sunset. Then it drove away. Really fast.",S('road',cam('wide',None,d=11),[A('me',0,2.6,'idle','neutral',ry=150)],[O('bus',0,-1.2,x=[-1,16],ease='in',nocol=1,bg=1)],time='sunset',sfx=['whoosh'])),
L("The street was empty. No people. Not one.",S('street',cam('far',0,'pull'),[A('me',0,0,'idle',['neutral','scared'])],time='sunset',vignette=.3)),
L("Only animals. And all of them were watching me.",S('street',cam('wide',None,'left'),[A('d2',-3,0,'sit','neutral',ry=20),A('cat',-1,-.6,'sit','neutral',ry=10),A('goosen',1,-.4,'idle','neutral',ry=-10),A('hare',3,0,'sit','neutral',ry=-20)],time='sunset',vignette=.4,sfx=[['riser',.3]])),
L("Aunt Olive's house was blue. The front door was wide open.",S('yard',cam('far',None,'push'),[A('me',0,2.4,'walk','neutral',ry=180,z=[4.2,1.4])],time='sunset')),
L("Hello? Nobody answered. But the soup on the table was still hot.",par(cam('wide',None),[A('me',-1.8,.2,'idle','neutral',ry=40)],[O('table',1.4,-.4),O('bowl',1.4,-.2,y=1.46)],sfx=['door'])),
L("On the wall hung a painting. A woman with a scarf, glasses, and a top hat.",par(cam('mid',None,'push',y=1.5,d=6.5,nofit=1),[],[FR()],sfx=['ding'])),
L("And under it was a note. Seven nights, seven rules.",par(cam('close',0),[A('me',0,0,'hold','neutral',hold=dict(o='paper',text='7 RULES',scale=.52,y=1.8,z=1.15))])),
L("Rule one. Say good evening to every dog.",par(cam('mid',None),[A('dog',0,0,'sit','neutral')],big=dict(text='1. GREET THE DOGS',size=90,color='#ffd23f',y=120),sfx=['tick'])),
L("Rule two. Never sit in the cat's chair.",par(cam('mid',None),[A('cat',0,-.5,'sit','smug',y=1.18)],[CH(0,-.6)],big=dict(text="2. THE CAT'S CHAIR",size=90,color='#ffd23f',y=120),sfx=['tick'])),
L("Rule three. Pay the goose with a compliment.",S('lake',cam('mid',None),[A('goose',0,0,'idle','angry')],**N,big=dict(text='3. PAY THE GOOSE',size=90,color='#ffd23f',y=120),sfx=['tick'])),
L("Rule four. When the pigeons freeze, you freeze.",S('street',cam('mid',None),[A('p1',-1.3,0,'freeze','neutral'),A('p2',0,.3,'freeze','neutral'),A('p1',1.3,0,'freeze','neutral')],**N,big=dict(text='4. FREEZE',size=90,color='#ffd23f',y=120),sfx=['tick'])),
L("Rule five. Never open the door for the hare.",yard(cam('mid',None),[A('hare',0,0,'sit','smug')],big=dict(text='5. NOT THE HARE',size=90,color='#ffd23f',y=120),sfx=['tick'])),
L("Rule six. Do not answer the owl.",S('park',cam('mid',None),[A('owl',0,0,'idle','neutral',noblink=1)],**N,big=dict(text='6. NO ANSWERS',size=90,color='#ffd23f',y=120),sfx=['tick'])),
L("And rule seven was scratched out. With claws.",par(cam('close',0,'zoom'),[A('me',0,0,'hold','shock',hold=dict(o='paper',text='7. //////',ink='#b3202a',scale=.52,y=1.62,z=1.15))],vignette=.5,big=dict(text='7. ???',size=110,y=120),sfx=['boom']),post=.3),
L("I laughed. Cute joke. Then something scratched at the door.",par(cam('mid',0),[A('me',0,0,'laugh',['laugh','shock'],faceat=.6)],vignette=.3,sfx=[['door',1.9],['door',2.4]]),post=.2),
# ---- 1
night(1,'yard'),
L("On the porch sat a huge dog. He was wearing a red scarf.",yard(cam('mid',None),[A('dog',0,0,'sit','neutral',scale=1.35)],sfx=['thud'])),
L("I almost said, shoo! Then I remembered the note.",yard(cam('mid',None),[A('me',-1.3,0,'point','angry',ry=60,anim_=0),A('dog',1.5,.2,'sit','neutral',ry=-50,scale=1.35)])),
L("Good evening, sir?",yard(cam('close',0),[A('me',0,0,'wave','scared',ry=20)]),post=.25),
L("His tail went crazy! And then twenty more dogs stepped out of the dark.",yard(cam('wide',None,'pull'),[A('dog',0,.8,'idle','happy',scale=1.35),A('d2',-3.2,-.6,'idle','happy',ry=20),A('d3',-1.7,-1.9,'idle','happy',ry=10),A('d4',1.7,-1.9,'idle','happy',ry=-10),A('d2',3.2,-.6,'idle','happy',ry=-20)],sfx=['bark',['bark',.8],['bark',1.5]])),
L("Good evening. Good evening. Good evening. And good evening to you too.",yard(cam('wide',None,'left'),[A('me',-2.6,.4,'wave','sleepy',ry=60),A('d2',-.2,0,'sit','happy',ry=-50),A('d3',1.6,-.4,'sit','happy',ry=-50),A('d4',3.4,0,'sit','happy',ry=-50)])),
L("It took two hours. One puppy came back three times. He just liked it.",yard(cam('mid',None),[A('me',-1.1,0,'idle','sleepy',ry=45),A('d4',1.1,.3,'jump','laugh',ry=-40,scale=.6)],sfx=['boing',['boing',.8]])),
L("Then the big dog did something strange. He put his scarf at my feet. And he bowed.",yard(cam('mid',None),[A('me',-1.5,0,'idle','shock',ry=50),A('dogn',1.7,.2,'lie','neutral',ry=-60,scale=1.35)],[O('scarf',.1,.9)],sfx=[['ding',1.6]])),
L("It smelled like lavender. Like somebody's aunt.",yard(cam('close',0),[A('me',0,0,'hold','neutral',hold=hold('scarf',.7,1.35))])),
L("I held it up to the painting. It was the same scarf. Exactly the same scarf.",par(cam('wide',None,'push',y=.6),[A('me',-1.8,-.6,'hold','shock',ry=130,hold=hold('scarf',.7,1.35))],[FR(x=.8)],sfx=['boom'])),
L("So where was Aunt Olive?",par(cam('close',0,'zoom'),[A('me',0,0,'idle','scared')],vignette=.45),post=.4),
# ---- 2
night(2,'yard'),
L("I couldn't sleep. So I called Mom. The line was terrible.",par(cam('mid',0),[A('me',0,0,'phone','sad',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],sfx=['click'])),
L("Mom? When did you last see Aunt Olive?",par(cam('close',0),[A('me',0,0,'phone','scared',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))])),
L("Sweetie? I can't hear you. Which aunt?",S('kitchen',cam('close',0),[A('mom',0,0,'phone','shock',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],time='inside'),who='mom'),
L("And the line went dead.",par(cam('mid',0,'pull'),[A('me',0,0,'hold','shock',hold=hold('phone',.6))],vignette=.5,sfx=['click','thud']),post=.35),
L("I was so tired. And by the fire stood one chair. Soft. Green. Perfect.",par(cam('mid',None),[],[CH(0,-.4)],sfx=['sparkle'])),
L("My knees were already bending. Then I saw the cat.",par(cam('mid',None),[A('me',-1.4,.3,'idle','sleepy',ry=40),A('cat',1.9,.7,'sit','angry',ry=-50)],[CH(.1,-1.4)],sfx=[['freeze',1.5]])),
L("He looked at me like I owed him money.",par(cam('close',0,'zoom'),[A('cat',0,0,'sit','smug',noblink=1)],sfx=['boom'])),
L("Rule two! I jumped up so fast, I hit my head on the lamp.",par(cam('mid',0),[A('me',0,0,'jump','shock')],shake=.5,sfx=['boing',['thud',.7]])),
L("Your chair, your majesty.",par(cam('mid',None),[A('me',-1.6,.3,'point','scared',ry=70),A('cat',1.9,.8,'sit','smug',ry=-50)],[CH(.5,-1.6)])),
L("The cat climbed up. He turned around three times. And he sat down.",par(cam('mid',None),[A('cat',0,-.3,'sit','smug',y=1.18,ry=[-720,0],dur=2.2)],[CH(0,-.4)],sfx=['pop',['pop',.7],['pop',1.4]])),
L("Then he coughed. And coughed. And out came... a pair of glasses.",par(cam('close',0),[A('cat',0,0,'sit','shock',shakehead=1)],sfx=['sneeze',['sneeze',.8]]),par(cam('mid',None,y=-.9),[A('cat',-.9,0,'sit','smug',ry=30)],[O('specs',1.2,.5,y=.42,scale=1.1)],sfx=['pop'])),
L("Glasses! Who eats glasses?",par(cam('close',0),[A('me',0,0,'handsup','shock')],sfx=['wah'])),
L("They were from the painting too. That made two.",par(cam('wide',None,'push',y=.6),[A('me',-1.8,-.6,'hold','neutral',ry=130,hold=hold('specs',.7,1.35))],[FR(x=.8)],sfx=['ding'])),
L("And I swear, the cat whispered.",par(cam('mid',None),[A('cat',-1,0,'sit','neutral',ry=30),A('me',1.2,0,'idle','scared',ry=-40)],vignette=.4)),
L("Four more.",par(cam('face',0,'zoom'),[A('cat',0,0,'sit','evil',noblink=1)],vignette=.55,sfx=['boom']),who='cat',post=.45),
# ---- 3
night(3,'lake'),
L("That was enough. I grabbed my suitcase. I was going home.",S('street',cam('wide',None),[A('me',0,0,'walk','angry',ry=90,x=[-2.4,1.8],hold=dict(o='suitcase',scale=.6,y=.5,z=.2,x=-.95))],**N,sfx=['whoosh'])),
L("But the only way out of town was the bridge. And on the bridge stood the goose.",S('lake',cam('wide',None,'push'),[A('goose',0,-2.6,'idle','angry',scale=1.3),A('me',-1.4,1.8,'idle','shock',ry=160)],**N,sfx=['siren'])),
L("She was wearing a top hat. And she looked furious.",S('lake',cam('close',0,'zoom'),[A('goose',0,0,'idle','angry')],**N,sfx=['boom'])),
L("Right. Pay the goose with a compliment. Um... nice hat?",S('lake',cam('mid',None),[A('me',-1.4,0,'shrug','scared',ry=50),A('goose',1.4,.2,'idle','angry',ry=-50)],**N)),
L("She hissed. Too easy.",S('lake',cam('close',0),[A('goose',0,0,'angry','angry')],**N,shake=.3,sfx=['whoosh'])),
L("You're... very tall? She came closer.",S('lake',cam('mid',None),[A('me',-1.5,0,'handsup','scared',ry=50),A('goose',0,.1,'walk','angry',ry=-90,x=[2.6,.9])],**N,sfx=['heartbeat'])),
L("So I panicked. And I told the truth.",S('lake',cam('close',0),[A('me',0,0,'idle','sad')],**N)),
L("I think you're lonely out here. And you guard this bridge better than anyone.",S('lake',cam('mid',None),[A('me',-1.4,0,'idle','neutral',ry=50),A('goose',1.3,.2,'idle',['angry','sad'],ry=-50)],**N,sfx=[['sparkle',1.6]])),
L("The goose went quiet. One tiny tear rolled down her beak.",S('lake',cam('close',0),[A('goose',0,0,'idle','cry')],**N),post=.3),
L("She took off the hat. And she gave it to me.",S('lake',cam('mid',None),[A('me',-1.3,0,'hold','love',ry=35,hold=hold('tophat',.7,1.3)),A('goosen',1.4,.2,'idle','happy',ry=-45)],**N,sfx=['ding'])),
L("So I can go? She shook her head. The bridge was closed.",S('lake',cam('mid',None),[A('me',-1.4,0,'idle','happy',ry=45),A('goosen',1.3,.2,'idle','sad',ry=-40,shakehead=1)],**N,sfx=['wah'])),
L("It was never a toll. She was never going to let me leave.",S('lake',cam('wide',0,'pull'),[A('me',0,1.2,'idle','scared')],**N,sfx=['boom'])),
L("I ran back to the house. And the painting had changed.",par(cam('wide',None,'push',y=.6),[A('me',-1.9,-.4,'idle','shock',ry=130)],[FR('aunt0',x=.8)],vignette=.4,sfx=['door'])),
L("No scarf. No glasses. No hat. And the woman looked... relieved.",par(cam('mid',None,'zoom',y=1.5,d=6,nofit=1),[],[FR('aunt0',f='happy')],vignette=.5,sfx=[['riser',.3]]),post=.45),
# ---- 4
night(4,'street'),
L("At midnight, the pigeons came. Hundreds of them.",S('townhall',cam('wide',None,'right'),[A('p1',-3.4,.6,'walk','neutral',ry=90),A('p2',-1.8,-.6,'walk','neutral',ry=-90),A('p1',0,.4,'walk','neutral',ry=90),A('p2',1.8,-.8,'walk','neutral',ry=-90),A('p1',3.4,.5,'walk','neutral',ry=90)],**N,sfx=['whoosh'])),
L("They walked around like tiny businessmen. Very busy. Very serious.",S('townhall',cam('mid',None),[A('p1',-1,0,'walk','angry',ry=90,x=[-1.8,.2]),A('p2',1.2,.9,'walk','angry',ry=-90,x=[2,.2])],**N,sfx=['tick',['tick',.4],['tick',.8]])),
L("And then, all of them stopped. In the same second.",S('townhall',cam('wide',None,'none'),[A('p1',-3,.4,'freeze','neutral',ry=90),A('p2',-1.3,-.6,'freeze','neutral',ry=90),A('p1',.4,.3,'freeze','neutral',ry=90),A('p2',2.2,-.5,'freeze','neutral',ry=90)],**N,sfx=['freeze']),post=.3),
L("When the pigeons freeze, you freeze.",S('townhall',cam('mid',0,'none'),[A('me',0,0,'freeze','shock')],**N,sfx=['tick'])),
L("Then I heard it. Something heavy. Right behind me.",S('townhall',cam('close',0,'zoom'),[A('me',0,0,'freeze','scared',noblink=1)],**SP,sfx=['thud',['thud',.9],['thud',1.8]])),
L("I couldn't turn around. I could only hear it breathing.",S('townhall',cam('mid',None),[A('me',-.6,1.2,'freeze','scared',noblink=1)],[O('eye2',1.0,-2.2,y=2.5,scale=1.3)],**SP,sfx=['heartbeat',['heartbeat',1.1]])),
L("My nose itched. My leg was shaking.",S('townhall',cam('face',0),[A('me',0,0,'freeze','cry',noblink=1)],**SP,sfx=['tick',['tick',.5],['tick',1.0]])),
L("It stopped next to my ear. And it sniffed.",S('townhall',cam('face',0,'push'),[A('me',0,0,'freeze','shock',noblink=1)],**SP,sfx=[['sneeze',1.6]]),post=.3),
L("One second. Five seconds. Ten seconds.",S('townhall',cam('mid',None,'none'),[A('p1',-1.4,0,'freeze','scared',ry=30),A('me',.5,0,'freeze','scared',noblink=1)],**SP,sfx=['tick',['tick',.7],['tick',1.4]]),post=.3),
L("Then it left. And the pigeons walked on, like nothing happened.",S('townhall',cam('wide',None),[A('me',0,0,'idle','sleepy'),A('p1',-2.6,.5,'walk','neutral',ry=90),A('p2',2.6,.2,'walk','neutral',ry=-90)],**N,sfx=['pop'])),
L("One of them dropped something on my head. For once, that was good news.",S('townhall',cam('mid',0),[A('me',0,0,'hold','shock',hold=hold('watch',.6,1.35))],**N,sfx=['thud'])),
L("A golden watch. And it was ticking backwards.",S('townhall',cam('close',None,'zoom',d=3.2,nofit=1),[],[O('watch',0,0,y=2.0,scale=1.5)],**N,sfx=['tick',['tick',.5],['tick',1.0],['tick',1.5]])),
L("Scarf. Glasses. Hat. Watch. Slowly, I got it. Somebody was sending me a costume.",par(cam('mid',None),[A('me',0,-1.2,'idle','scared')],[O('table',0,1.1,w=4.2),O('scarf',-1.5,1.2,y=1.46,scale=.7),O('tophat',-.5,1.2,y=1.46,scale=.7),O('specs',.5,1.3,y=1.75,scale=.8),O('watch',1.5,1.3,y=1.95,scale=.6)],vignette=.45,sfx=['ding',['ding',.6],['ding',1.2],['ding',1.8]]),post=.4),
# ---- 5
night(5,'yard'),
L("Knock. Knock. Knock. I looked through the window.",par(cam('mid',None),[A('me',-1.2,.2,'creep','scared',ry=90,x=[-2.4,-1.1])],[O('door',1.6,-3.9)],sfx=['thud',['thud',.5],['thud',1.0]])),
L("It was a hare. A very wet, very sad hare.",yard(cam('close',0),[A('hare',0,0,'sit','cry')],sfx=['wah'])),
L("Please! It's raining! I'm so cold!",yard(cam('mid',0),[A('hare',0,0,'scared','cry')]),who='hare'),
L("It wasn't raining. He had just dunked his head in a bowl of water.",yard(cam('mid',None,'pull',y=-.7),[A('hare',-.9,0,'sit','smug',ry=20),],[O('bowl',1.0,.3,scale=1.5,fill='#7fd4ff')],sfx=['pop'])),
L("Rule five. Never open the door for the hare.",par(cam('close',0),[A('me',0,0,'idle','smug',shakehead=1)])),
L("So he knocked all night. He sang. He cried.",yard(cam('mid',0),[A('hare',0,0,'dance','cry')],sfx=['thud',['thud',.6],['wah',1.2]])),
L("He even ordered a pizza to my address.",yard(cam('mid',None,y=-.8),[A('hare',-1.1,0,'sit','smug',ry=30)],[O('pizza',1.5,.2,y=.95,rx=62,scale=1.05)],sfx=['ding'])),
L("I was so hungry. But I did not open that door.",par(cam('mid',0),[A('me',0,0,'cry','cry')],sfx=['wah'])),
L("At sunrise, it got quiet. Finally. I turned around.",par(cam('close',0),[A('me',0,0,'idle',['happy','shock'],ry=[30,-20])],time='inside'),post=.2),
L("And the hare was sitting in my kitchen. He had dug a tunnel.",S('kitchen',cam('mid',None),[A('hare',0,0,'sit','smug')],[O('rock',-1.6,-.2,scale=.7,color='#8a5a34'),O('rock',1.7,-.5,scale=.9,color='#8a5a34')],time='inside',fx='dust',fxat=[0,.3,0],sfx=['boom'])),
L("You never opened the door. Well played, kid.",S('kitchen',cam('close',0),[A('hare',0,0,'sit','happy')],time='inside'),who='hare'),
L("He gave me an old, heavy key. And then he stopped smiling.",S('kitchen',cam('mid',None),[A('me',-1.3,0,'hold','neutral',ry=35,hold=hold('key',.8,1.35)),A('hare',1.3,.2,'sit',['happy','scared'],ry=-40)],time='inside',sfx=['ding'])),
L("Whatever you do, don't put them on!",S('kitchen',cam('face',0,'zoom'),[A('hare',0,0,'sit','scared',noblink=1)],time='spooky',vignette=.5,sfx=['boom']),who='hare'),
L("Put what on? But he was already gone.",S('kitchen',cam('mid',0,'pull'),[A('me',0,0,'shrug','scared')],time='inside',sfx=['whoosh']),post=.4),
# ---- 6
night(6,'park'),
L("I woke up. An owl was standing in my bedroom. With a lantern.",S('room',cam('wide',None,'push'),[A('me',-1.6,.2,'sit','shock',y=.75,ry=20),A('owl',1.6,.6,'idle','neutral',ry=-40,noblink=1,scale=1.2)],[O('bed',-1.6,.8),O('lantern',2.7,.9)],**N,sfx=['riser'])),
L("Who?",S('room',cam('close',0,'zoom'),[A('owl',0,0,'idle','neutral',noblink=1)],**N,sfx=['boom']),who='owl',post=.3),
L("Rule six. Do not answer the owl.",S('room',cam('close',0),[A('me',0,0,'idle','scared')],**N)),
L("Who are you?",S('room',cam('face',0,'push'),[A('owl',0,0,'idle','neutral',noblink=1)],**SP),who='owl',post=.25),
L("I pressed both hands on my mouth.",S('room',cam('mid',0),[A('me',0,0,'cry','shock')],**N)),
L("Who sent you here? Who is your aunt?",S('room',cam('face',0,'zoom'),[A('owl',0,0,'idle','evil',noblink=1)],**SP,sfx=['heartbeat',['heartbeat',1.2]]),who='owl',post=.3),
L("And that's when it hit me. I didn't know.",S('room',cam('face',0),[A('me',0,0,'idle',['scared','shock'])],**SP,sfx=[['boom',1.4]])),
L("Mom never had a sister. There was no photo. No birthday card. Nothing.",S('room',cam('mid',0,'pull'),[A('me',0,0,'idle','scared')],**N),post=.2),
L("The owl smiled. Owls can't smile. This one did.",S('room',cam('close',0),[A('owl',0,0,'idle','smug',noblink=1)],**SP,sfx=['riser'])),
L("It left the lantern. And behind the painting, I found a tiny door.",par(cam('wide',None,'push'),[A('me',-1.5,.6,'hold','shock',ry=130,hold=hold('lantern',.8,1.0))],[O('door',1.2,-4.3,scale=.75)],vignette=.45,sfx=['ding','door'])),
L("I had the key.",par(cam('close',0),[A('me',0,0,'hold','neutral',hold=hold('key',.8,1.35))],vignette=.45,sfx=['click']),post=.45),
# ---- 7
night(7,'yard','spooky'),
L("Stairs. Down, and down, and down.",S('cellar',cam('mid',0),[A('me',0,0,'creep','scared',ry=70,hold=hold('lantern',.8,1.0))],**N,sfx=['thud',['thud',.7],['thud',1.4]])),
L("At the bottom, there was a room full of paintings.",S('cellar',cam('wide',None,'left',y=.5),[A('me',0,1.4,'idle','shock',ry=180)],[O('frame',-2.6,-4.6,y=4,who='a1'),O('frame',0,-4.6,y=4,who='a2'),O('frame',2.6,-4.6,y=4,who='a3')],**N,sfx=['riser'])),
L("Aunt Rose. Aunt Mabel. Aunt June. Forty different women. And all of them wore the same scarf.",S('cellar',cam('mid',None,'push',y=1.5,d=6,x=-2.6,nofit=1),[],[O('frame',-2.6,-4.6,y=4.1,who='a1')],**N,sfx=['tick']),S('cellar',cam('mid',None,'push',y=1.5,d=6,nofit=1),[],[O('frame',0,-4.6,y=4.1,who='a2')],**N,sfx=['tick']),S('cellar',cam('mid',None,'pull',y=1.5,d=7,x=1,nofit=1),[],[O('frame',-.6,-4.6,y=4.1,who='a3'),O('frame',2.4,-4.6,y=4.1,who='aunt')],**N,sfx=['tick'])),
L("And one empty frame. With my name on it.",S('cellar',cam('mid',None,'zoom',y=1.5,d=6,nofit=1),[],[O('frame',0,-4.6,y=4.1,text='SAM',bg='#2a2438')],**SP,sfx=['boom']),post=.45),
L("There was never one Aunt Olive. Aunt Olive is a job.",S('cellar',cam('close',0,'zoom'),[A('me',0,0,'idle','shock')],**SP,sfx=['riser'])),
L("Somebody has to stay here. And feed them. Forever.",S('cellar',cam('mid',0,'pull'),[A('me',0,0,'idle','scared')],**SP,sfx=['heartbeat',['heartbeat',1.2]])),
L("The door slammed shut. They were all standing behind me.",S('cellar',cam('wide',None,'zoom'),[A('me',0,1.8,'scared','scared'),A('dogn',-3.3,0,'sit','neutral',ry=30),A('cat',-1.8,-1,'sit','neutral',ry=20),A('goosen',1.8,-1,'idle','neutral',ry=-20),A('hare',3.3,0,'sit','sad',ry=-30)],**SP,shake=.6,sfx=['boom','door'])),
L("Good evening, Auntie.",S('cellar',cam('close',0),[A('dogn',0,0,'sit','neutral')],**SP,sfx=['heartbeat']),who='dogn',post=.4),
L("The dog brought the scarf. The cat brought the glasses. And my arms started moving on their own.",S('cellar',cam('mid',None),[A('dogn',-1.9,0,'sit','neutral',ry=40),A('cat',1.9,.2,'sit','neutral',ry=-40),A('me',0,-.8,'hold','scared',hold=hold('scarf',.7,1.3))],**SP,sfx=[['riser',1.0]])),
L("Think, Sam! Think! I held the note up to the lantern. And there it was. Rule seven.",S('cellar',cam('close',0),[A('me',0,0,'hold','shock',hold=dict(o='paper',text='RULE 7',ink='#b3202a',scale=.52,y=1.62,z=1.15))],**SP,sfx=['ding'])),
L("Whoever wears all six things, must stay.",S('cellar',cam('mid',0),[A('me',0,0,'hold','neutral',hold=dict(o='paper',text='RULE 7',ink='#b3202a',scale=.52,y=1.62,z=1.15))],**SP,big=dict(text='WHOEVER WEARS THEM, STAYS',size=80,y=120)),post=.2),
L("Whoever. It didn't say a kid. It didn't even say... a person.",S('cellar',cam('close',0,'zoom'),[A('me',0,0,'idle',['neutral','smug'],faceat=.6)],**SP,sfx=[['sparkle',2.4]]),post=.25),
L("I looked at the goose. The goose who never wanted anyone to leave.",S('cellar',cam('mid',None),[A('me',-1.4,0,'idle','smug',ry=50),A('goosen',1.4,.2,'idle','sad',ry=-50)],**N)),
L("The goose who was so, so lonely.",S('cellar',cam('close',0),[A('goosen',0,0,'idle','sad')],**N,sfx=['wah'])),
L("Hey, I said. That hat always looked better on you.",S('cellar',cam('mid',None),[A('me',-1.3,0,'hold','love',ry=50,hold=hold('tophat',.7,1.3)),A('goosen',1.5,.2,'idle','shock',ry=-50)],**N,sfx=['ding'])),
L("Scarf. Glasses. Hat. Watch. Key. Lantern. Click.",S('cellar',cam('close',0,'push'),[A('gaunt',0,0,'idle',['shock','happy'])],**N,sfx=['pop',['pop',.5],['pop',1.0],['pop',1.5],['pop',2.0],['click',2.9]]),post=.3),
L("The whole house shook. Everybody held their breath.",S('cellar',cam('wide',None),[A('me',0,1.2,'scared','scared'),A('dogn',-2.6,0,'sit','scared',ry=20),A('hare',2.6,0,'sit','scared',ry=-20)],**SP,shake=1,shakedecay=0,sfx=['boom','riser']),post=.3),
L("And the goose became... Aunt Goose!",S('cellar',cam('mid',None,'zoom'),[A('gaunt',0,0,'cheer','love',scale=1.2)],time='inside',flash=1,fx='confetti',sfx=['cheer','boom'],big=dict(text='AUNT GOOSE',color='#ffd23f'))),
L("The dogs went wild. The cat gave her his chair. The good chair!",par(cam('wide',None),[A('gaunt',0,-.4,'sit','love',y=1.35),A('dogn',-2.6,.2,'jump','laugh',ry=40),A('cat',2.4,.2,'sit','happy',ry=-40)],[CH(0,-.6)],time='inside',fx='confetti',sfx=['cheer','bark'])),
L("She wasn't lonely anymore. She had a whole town to boss around.",S('townhall',cam('wide',None),[A('gaunt',0,.9,'angry','smug'),A('d2',-2.6,-.4,'sit','happy',ry=30),A('d3',2.6,-.4,'sit','happy',ry=-30)],time='day',sfx=['siren'])),
L("And that heavy thing from night four? A cow. With a cold. She just wanted a hug.",S('townhall',cam('mid',None),[A('cow',1.3,-.2,'idle','love',ry=-30,scale=1.5),A('me',-1.5,.4,'laugh','laugh',ry=40)],time='day',fx='hearts',fxat=[0,2,0],sfx=['wah',['sparkle',1.5]])),
L("Then the painting went pop. And the real Olive fell out. In pajamas.",par(cam('mid',None),[A('olive',0,.2,'idle','shock')],time='inside',fx='smoke',fxat=[0,1,0],sfx=['pop','thud'])),
L("Is it still nineteen ninety-six?",par(cam('close',0),[A('olive',0,0,'idle','neutral')],time='inside'),who='olive'),
L("Um. No. But wait until you see phones.",par(cam('mid',None),[A('me',-1.1,0,'hold','smug',ry=30,hold=hold('phone',.6)),A('olive',1.2,0,'idle','shock',ry=-40)],time='inside',sfx=['ding'])),
L("We walked over the bridge together. Nobody stopped us.",S('lake',cam('wide',None),[A('me',.75,-7,'walk','happy',ry=180,z=[-6.6,-9.6],y=.28),A('olive',-.65,-4,'walk','happy',ry=180,z=[-4.2,-7.2],y=.28)],time='sunset',sfx=['sparkle'])),
L("And when the bus came, I finally called Mom. The line was perfect.",S('road',cam('mid',0),[A('me',0,2.2,'phone','happy',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],[O('bus',1.5,-1.6,bg=1)],time='sunset',sfx=['ding'])),
L("Mom! Why did you send me to that crazy town?",S('street',cam('close',0),[A('me',0,0,'phone','angry',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],time='sunset')),
L("She was quiet for a very long time.",S('kitchen',cam('mid',0),[A('mom',0,0,'phone','scared',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],time='night',vignette=.4),post=.3),
L("Sweetie... I never texted you. I thought you were in your room.",S('kitchen',cam('close',0,'zoom'),[A('mom',0,0,'phone','scared',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],time='night',vignette=.5,sfx=['boom']),who='mom',post=.3),
L("And I can hear you. Snoring. Upstairs.",S('kitchen',cam('face',0,'push'),[A('mom',0,0,'phone','shock')],time='spooky',vignette=.55,sfx=['heartbeat',['heartbeat',1.2]]),who='mom',post=.45),
L("I looked up. The bus had no driver. Just a hare. With a very big smile.",S('road',cam('mid',None),[A('me',-1.5,2.4,'idle','shock',ry=40),A('hare',1.5,2.2,'sit','evil',ry=-30)],[O('bus',0,-2.2,bg=1)],time='spooky',vignette=.4,sfx=['riser'])),
L("Next stop. Rule number eight!",S('road',cam('close',0,'zoom'),[A('hare',0,2,'sit','evil',noblink=1)],time='spooky',vignette=.5,sfx=['boom'],big=dict(text='RULE 8',size=130)),who='hare',post=.3),
L("So what do I do? A, pull the emergency brake. Or B, read rule eight?",S('road',cam('mid',0),[A('me',0,2.2,'shrug','scared')],time='spooky',vignette=.35,sfx=['tick',['tick',.6],['tick',1.2]],big=dict(text='A or B?',color='#ffd23f',size=130))),
L("Tell me in the comments. Your answer decides part two.",S('road',cam('close',0),[A('me',0,2.2,'point','smug')],time='spooky',vignette=.35,sfx=['ding'],big=dict(text='PART 2?',color='#ffd23f',size=130)),post=1.2),
]
ix=lambda t: next(i for i,l in enumerate(X) if l['say'].startswith(t))
nt=[ix(f'Night {n}.') for n in ('one','two','three','four','five','six','seven')]
save('2027-01-02_town_long',dict(format='long',narrator=dict(speed=1.05),title="I Survived 7 Nights In A Town Where Animals Make The Rules",topic="Long story: Sam must survive seven nights with seven animal rules; six items form the costume of Aunt Olive, a job somebody has to keep; he gives the job to the lonely goose; hare drives the bus to rule eight",mood='spooky',twist=ix('There was never one'),
 music_changes=[[2,'silly'],[7,'spooky'],[nt[0]+2,'silly'],[nt[0]+9,'spooky'],[nt[1]+5,'silly'],[nt[1]+14,'spooky'],[nt[2]+1,'chase'],[nt[2]+8,'sweet'],[nt[2]+12,'spooky'],[nt[3]+1,'silly'],[nt[3]+5,'spooky'],[nt[4]+2,'silly'],[nt[4]+13,'spooky'],[nt[5],'spooky'],[ix('I looked at the goose'),'sweet'],[ix('And the goose became'),'silly'],[ix('She was quiet'),'spooky']],
 silence=[ix('When the pigeons freeze, you'),ix('It stopped next')],publish_at='2027-01-02T19:00:00Z',
 description="""Seven nights. Seven rules. Break one, and you never go home.

Sam thinks he is just visiting his Aunt Olive. But in this town, the animals make the rules, and rule number seven has been scratched out. With claws.

What should Sam do next: A, pull the emergency brake, or B, read rule eight? Your comments decide part two.

{CHAPTERS}

Original fictional story. Blocky 3D animation and voices made with AI and code.""",
 tags=['in this town','7 nights','animals make the rules','scary story','funny story','animated story','storytime','3d animation','blocky animation','cartoon story','plot twist','rules story','talking animals','spooky story','animation'],caption="7 nights. 7 animal rules. 1 missing aunt.",cast=cast),X)
