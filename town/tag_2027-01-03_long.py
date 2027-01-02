"""Langes Video Teil 2 (2027-01-03): Bus der verlorenen Dinge, 6 Haltestellen, Wendung: der Schlafende ist Sam."""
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
 'p1':dict(kind='pigeon'),'p2':dict(kind='pigeon',color='#a7afc2'),'hare':dict(kind='hare',hat='top',voice=V('am_puck',1.08,1.05)),'owl':dict(kind='owl',voice=V('am_onyx',.85,.85)),'cow':dict(kind='cow'),
 'aunt':{**aunt,'hat':'top','glasses':1,'tie':RED},'aunt0':aunt,'olive':{**aunt,'dress':'#ff8fb6','shirt':'#ff8fb6','pants':'#ff8fb6','voice':V('bf_emma',1.0,1.0)},
 'a1':{**aunt,'hat':'top','glasses':1,'hairColor':'#7a3b22','skin':'tan','tie':RED},'a2':{**aunt,'hat':'top','glasses':1,'hairColor':'#2a1c18','skin':'dark','tie':RED},'a3':{**aunt,'hat':'top','glasses':1,'hair':'bun','hairColor':'#e8a33d','tie':RED}}
N=dict(time='night',vignette=.35); SP=dict(time='spooky',vignette=.45)
yard=lambda c,a,o=(),**k: S('yard',c,a,o,**{**N,**k})
par=lambda c,a,o=(),**k: S('parlor',c,a,o,**{'time':'night',**k})
CH=lambda x=0,z=-1.0,**k: O('chair',x,z,color='#3f8f5a',scale=1.25,**k)
FR=lambda who='aunt',x=0,f='neutral',**k: O('frame',x,-4.6,y=4.1,who=who,face=f,scale=1.15,**k)
night=lambda n,s,t='night': L(f"Night {['one','two','three','four','five','six','seven'][n-1]}.",S(s,cam('far',None,'push'),[A('me',0,2.2,'idle','neutral',ry=180)],time=t,vignette=.55,sfx=['boom'],big=dict(text=f'NIGHT {n}',color='#ffd23f',size=210,y=300)),pre=.35,post=.55)
hold=lambda o,s=.6,y=1.25: dict(o=o,scale=s,y=y,z=1.12)
cast['me2']=dict(me)
cast['grandpa']=dict(shirt='#8a6a4a',pants='#4a4a5a',hair='bald',beard='#dcdcdc',stache='#dcdcdc',glasses=1,skin='light',voice=V('am_michael',.85,.9))
stopn=lambda n,t='night': L(f"Stop {['one','two','three','four','five','six'][n-1]}.",S('road',cam('far',None,'push'),[A('me',0,2.4,'idle','neutral',ry=180)],[O('bus',0,-1.4,bg=1,nocol=1)],time=t,vignette=.55,sfx=['boom'],big=dict(text=f'STOP {n}',color='#ffd23f',size=210,y=300)),pre=.35,post=.55)
bus=lambda c,a,o=(),**k: S('road',c,a,[O('bus',0,-3.4,bg=1,nocol=1),*o],**{'time':'night','vignette':.3,**k})
H=lambda o,s=.6,y=.55: O(o,0,0,y=y,scale=s)
def item(o,x,z=.9,s=.55,y=.7): return O(o,x,z,y=y,scale=s)
BELL=dict(o='balloon',scale=.01)
X=[
L("In this town, the bus never stops. Unless somebody rings the bell. And tonight, that somebody is me!",bus(cam('wide',None,'zoom'),[A('me',-1.3,1.4,'hold','scared',ry=30,hold=dict(o='key',scale=.5,y=1.4,z=1.1)),A('hare',1.4,-.4,'sit','evil',ry=-30)],shake=.5,sfx=['boom','whoosh'],big=dict(text='DING!'))),
L("Last time, I climbed onto that bus. The hare was driving. And his smile was way too big.",bus(cam('mid',None),[A('hare',0,0,'sit','evil',ry=20,noblink=1)],vignette=.5,sfx=['riser'])),
L("Rule number eight, he said. Do not get off. Not until the very last stop.",bus(cam('close',0,'zoom'),[A('hare',0,0,'sit','smug')],vignette=.5,sfx=['ding']),who='hare'),
L("Ring the bell for anything lost. And carry it home.",bus(cam('mid',0),[A('me',0,0,'hold','neutral',hold=dict(o='paper',text='RULE 8',ink='#b3202a',scale=.52,y=1.62,z=1.15))],sfx=['tick'],big=dict(text='RING FOR THE LOST',size=80,y=120,color='#ffd23f'))),
L("Lost? I looked at the seats. Every single seat was full. Of animals.",bus(cam('wide',None,'left'),[A('p1',-3,0,'sit','neutral',ry=30),A('owl',-1,-.4,'sit','neutral',ry=10),A('goosen',1,-.4,'sit','neutral',ry=-10),A('cat',3,0,'sit','neutral',ry=-30)],sfx=[['riser',.2]])),
L("A pigeon with a mitten. An owl with a tooth. A goose with a balloon. A cat with a microphone. A dog with a watch.",bus(cam('wide',None),[A('p1',-3,0,'sit','neutral',ry=30),A('owl',-1,-.4,'sit','neutral',ry=10),A('goosen',1,-.4,'sit','neutral',ry=-10),A('cat',3,0,'sit','neutral',ry=-30)],[item('scarf',-3.2),item('coin',-1.2),item('balloon',.8),item('mic',2.8)],sfx=['pop',['pop',.7],['pop',1.4],['pop',2.1]])),
L("And one empty seat at the very back. With a little sign. It said: Sam.",bus(cam('mid',None),[A('me',-1,.8,'idle','shock',ry=40)],[O('chair',1.4,-.6,color='#3f8f5a'),O('paper',1.4,-.2,text='SAM',y=1.2,scale=.5)],sfx=['boom']),post=.3),
L("My name was on a seat. On a bus. In a town I'd known for exactly one week.",bus(cam('close',0),[A('me',0,0,'idle','scared')],vignette=.45,sfx=['heartbeat'])),
L("I remembered what Mom had said. I can hear you. Snoring. Upstairs.",S('kitchen',cam('close',0),[A('mom',0,0,'phone','scared',hold=dict(o='phone',scale=.4,x=.5,y=2.3,z=.95))],time='night',vignette=.5),who='mom'),
L("Was I asleep? Or was this real? The hare tipped his hat.",bus(cam('mid',None),[A('me',-1.2,.6,'idle','scared',ry=40),A('hare',1.3,0,'sit','smug',ry=-35)],sfx=['ding'])),
L("The bus smelled like pancakes and old books. Weird. Warm. Like a place I had been before.",bus(cam('close',0),[A('me',0,0,'idle','neutral',look=[.4,0])],sfx=['pop'])),
L("Above the mirror hung a sign. Lost and Found. No refunds. No questions. Good luck.",bus(cam('mid',None),[A('hare',1.3,0,'sit','smug',ry=-20)],[O('paper',-2.2,.6,text='LOST & FOUND',y=1.6,scale=.6)],sfx=['ding'])),
L("Next stop, the lost and found. Hold on tight!",bus(cam('close',0,'zoom'),[A('hare',0,0,'sit','evil')],sfx=['whoosh','boom'],flash=1),who='hare',post=.3),
# ---- 1
stopn(1),
L("The bus squealed to a halt in a snowy street. Big flakes. Total silence.",S('street',cam('wide',None),[A('me',0,2.4,'idle','neutral',ry=180)],[O('bus',0,-1.4,bg=1,nocol=1)],fx='snow',time='night',vignette=.3,sfx=['whoosh'])),
L("The pigeon climbed down. He was holding something tiny. And red.",S('street',cam('mid',None),[A('p1',0,0,'idle','neutral')],[item('scarf',.3,.9,.4,.6)],fx='snow',time='night',sfx=['pop'])),
L("A mitten. I knew this mitten. I was six. I lost it in the snow.",S('street',cam('close',0),[A('me',0,0,'hold','shock',hold=dict(o='scarf',scale=.5,y=1.2,z=1.15))],fx='snow',time='night',sfx=['ding'])),
L("I cried for an hour. Until Dad gave me his glove. It was way too big.",S('street',cam('mid',None),[A('me',-1,0,'cry','cry',ry=40),A('baker',1.2,0,'idle','happy',ry=-40)],fx='snow',time='night',sfx=[['wah',.3]])),
L("Somebody kept it safe for six years. The pigeon cooed. And he bowed.",S('street',cam('mid',None),[A('p1',1.2,.2,'idle','happy',ry=-40),A('me',-1.1,0,'hold','love',ry=40,hold=dict(o='scarf',scale=.5,y=1.2,z=1.1))],fx='snow',time='night',sfx=['sparkle'])),
L("Snow crunched behind me. I turned. Tiny footprints. Size six. Mine, I realized.",S('street',cam('mid',0),[A('me',0,0,'idle','shock',ry=20)],fx='snow',time='night',sfx=['tick',['tick',.5]])),
L("Thank you, I said. It sounded so small. But the pigeon cooed like it was the nicest thing anyone had ever said.",S('street',cam('mid',None),[A('me',-1.1,0,'wave','happy',ry=40),A('p1',1.2,.2,'idle','love',ry=-40)],fx='snow',time='night',sfx=['sparkle'])),
L("I pulled the cord. Ding! The mitten was way too small. But it was warm.",bus(cam('close',0),[A('me',0,0,'hold','happy',hold=dict(o='scarf',scale=.5,y=1.2,z=1.15))],sfx=['ding','sparkle'],fx='hearts')),
L("I looked for the pigeon. His seat was empty. Just a feather. And it was warm too.",bus(cam('mid',None),[A('me',-1.3,.6,'idle','shock',ry=40)],[O('chair',1.3,-.6,color='#3f8f5a')],sfx=['pop'])),
# ---- 2
stopn(2),
L("The second stop was a bedroom. A tiny one. With a pillow and a lamp.",S('room',cam('wide',None),[A('me',0,2.4,'idle','neutral',ry=180)],[O('bed',0,-1.2)],time='inside',sfx=['whoosh'])),
L("The owl flew in. He dropped a tooth in my hand. A baby tooth.",S('room',cam('mid',None),[A('owl',1.3,0,'idle','neutral',ry=-40),A('me',-1,0,'hold','shock',ry=40,hold=dict(o='coin',scale=.4,y=1.2,z=1.1))],[O('bed',-2.4,-1.4)],time='inside',sfx=['ding'])),
L("I'd put that under my pillow, when I was seven. And nothing ever came.",S('room',cam('close',0),[A('me',0,0,'sit','sad')],time='night',vignette=.35,sfx=[['wah',.5]])),
L("I waited all night. I cried. I told myself the tooth fairy hated me.",S('room',cam('mid',None),[A('me',0,.2,'cry','cry')],[O('bed',-2.2,-1.2)],time='night',vignette=.4)),
L("The owl cleared his throat. She overslept, he said. Ten years. She's very sorry.",S('room',cam('close',0),[A('owl',0,0,'idle','sad')],time='inside',sfx=['pop']),post=.2),
L("The owl pulled out a tiny notebook. Lost teeth, one thousand four hundred. Yours was number one.",S('room',cam('mid',None),[A('owl',1,0,'idle','smug',ry=-30),A('me',-1.2,0,'idle','laugh',ry=40)],[O('bed',-2.4,-1.4)],time='inside',sfx=['pop'])),
L("She's been crying on a cloud for ten years, he said. Very dramatic. Lots of thunder.",S('sky',cam('mid',None),[A('owl',0,0,'idle','sad')],time='storm',sfx=['boom'])),
L("I forgive her, I said. The owl wrote it down. In ink. Very, very carefully.",S('room',cam('close',0),[A('owl',0,0,'idle','happy')],time='inside',sfx=['ding'])),
L("I burst out laughing. The owl laughed. The whole bus laughed.",bus(cam('wide',None),[A('me',0,1.2,'laugh','laugh'),A('owl',-2,-.4,'sit','laugh',ry=20),A('goosen',2,-.4,'sit','laugh',ry=-20)],fx='confetti',sfx=['cheer','pop'])),
L("I pulled the cord. Ding! And the tooth turned into a shiny gold coin.",bus(cam('close',0),[A('me',0,0,'hold','happy',hold=dict(o='coin',scale=.5,y=1.2,z=1.15))],fx='sparkle',sfx=['ding','sparkle'])),
# ---- 3
stopn(3),
L("Stop three was a windy beach. And a goose. Running after a balloon.",S('lake',cam('wide',None),[A('goosen',0,.6,'run','angry',ry=90,x=[-2,1.5])],[O('balloon',1.8,-1,y=[1.6,2.4],scale=.9)],time='day',sfx=['whoosh','pop'])),
L("A red balloon. I remembered. I was eight. It slipped out of my hand.",S('lake',cam('mid',None),[A('me',-1,0,'handsup','sad',ry=40)],[O('balloon',1.4,-.6,y=[1.2,3.4],scale=.9)],time='day',sfx=[['wah',.6]])),
L("I cried so loud, the whole beach turned around. I was so embarrassed.",S('lake',cam('wide',None),[A('me',0,1.4,'cry','cry'),A('girl',-2.2,-.6,'laugh','laugh',ry=30),A('runner',2.2,-.6,'laugh','laugh',ry=-30)],time='day')),
L("But the goose caught it. Every year on my birthday, she kept chasing it.",S('lake',cam('mid',None),[A('goosen',0,0,'jump','happy')],[O('balloon',1.5,-.6,y=1.6,scale=.9)],time='day',sfx=['boing',['boing',.8]])),
L("She flew all the way to the moon and back. Honk.",S('lake',cam('close',0),[A('goosen',0,0,'idle','happy')],time='sunset',sfx=['pop'])),
L("She handed me the string. The balloon was a little saggy now. Like a tired old friend.",S('lake',cam('mid',None),[A('goosen',1.2,.2,'idle','happy',ry=-40),A('me',-1,0,'hold','love',ry=40,hold=dict(o='balloon',scale=.6,y=1.2,z=1.1))],time='sunset',sfx=['pop'])),
L("I tied it to my wrist. Just in case. Nobody was flying away this time.",S('lake',cam('close',0),[A('me',0,0,'hold','happy',hold=dict(o='balloon',scale=.5,y=1.1,z=1.15))],time='sunset',fx='sparkle',sfx=['ding'])),
L("The goose honked. In goose, that means: you're welcome. Or: give me a snack. Hard to tell.",S('lake',cam('close',0),[A('goosen',0,0,'idle','smug')],time='sunset',sfx=['pop'])),
L("I pulled the cord. Ding! Somebody kept trying, for me. That felt like a hug.",bus(cam('mid',None),[A('me',-1,.6,'hug','love',ry=80),A('goosen',1,0,'sit','love',ry=-70)],fx='hearts',sfx=['ding','sparkle'])),
# ---- 4
stopn(4),
L("The fourth stop was a school stage. Curtains. One spotlight. Me, age nine.",S('class',cam('wide',None),[A('me',0,1.2,'freeze','scared')],time='inside',vignette=.4,sfx=['whoosh','tick'])),
L("The school play. I had one line. I opened my mouth. And nothing came out.",S('class',cam('close',0),[A('me',0,0,'freeze','scared')],time='inside',vignette=.5,sfx=['heartbeat']),post=.3),
L("Everybody stared. Somebody giggled. I ran off the stage. And never sang again.",S('class',cam('wide',None),[A('me',0,1,'run','cry',ry=90,x=[-1,2]),A('girl',-2,-.6,'laugh','laugh',ry=30)],time='inside',sfx=['whoosh',['wah',.5]])),
L("The cat walked into the spotlight. He had a tiny microphone. It glowed.",S('class',cam('mid',None),[A('cat',0,0,'sit','neutral')],[item('mic',.6,.9,.6,.6)],time='inside',vignette=.4,sfx=['ding'])),
L("Nobody remembers who giggled, the cat purred. But everybody remembers who sang.",S('class',cam('close',0),[A('cat',0,0,'sit','smug')],time='inside',vignette=.3,sfx=['ding']),who='cat'),
L("Your voice, Sam. It ran away that day. I kept it warm.",S('class',cam('close',0),[A('cat',0,0,'sit','happy')],time='inside',vignette=.3,sfx=['sparkle']),who='cat'),
L("I took the microphone. My hands were shaking. I opened my mouth. And I sang.",S('class',cam('mid',0),[A('me',0,0,'hold','neutral',hold=dict(o='mic',scale=.5,y=1.2,z=1.1))],time='inside',vignette=.3,sfx=['riser'])),
L("My voice cracked. Then it wobbled. Then it found its note. It was a song about a goose.",S('class',cam('close',0),[A('me',0,0,'hold','happy',hold=dict(o='mic',scale=.5,y=1.1,z=1.15))],time='inside',sfx=['sparkle'])),
L("I made it up on the spot. The goose in the third row cried. Happy crying.",S('class',cam('mid',None),[A('goosen',0,0,'idle','love')],time='inside',fx='hearts',sfx=['sparkle'])),
L("Badly. Terribly badly. The bus cheered so hard, the windows rattled.",bus(cam('wide',None),[A('me',0,1.2,'dance','laugh'),A('cat',-2,-.4,'dance','laugh',ry=20),A('owl',2,-.4,'cheer','laugh',ry=-20)],fx='confetti',shake=.4,sfx=['cheer','boom'])),
L("I rang the bell. Ding! The hare glanced back at me. And he looked... proud.",bus(cam('mid',None),[A('me',-1.2,.6,'cheer','happy',ry=40),A('hare',1.3,0,'sit','happy',ry=-35)],sfx=['ding'])),
# ---- 5
stopn(5),
L("Stop five was a quiet lake. With an old wooden dock. And a very old dog.",S('lake',cam('wide',None),[A('dogn',0,.6,'sit','sad',ry=20)],time='sunset',vignette=.3,sfx=['whoosh'])),
L("He held out a wristwatch. Gold. Scratched. With the strap chewed up.",S('lake',cam('close',0),[A('dogn',0,0,'sit','neutral')],[item('watch',.6,.9,.5,.5)],time='sunset',sfx=['ding'])),
L("Grandpa's watch. He dropped it here. Five summers ago. And he never found it.",S('lake',cam('mid',None),[A('me',-1,0,'hold','shock',ry=40,hold=dict(o='watch',scale=.45,y=1.2,z=1.1)),A('grandpa',1.3,0,'sad','sad',ry=-40)],time='sunset',sfx=['wah'])),
L("He looked for it every summer. He searched the whole bottom of the lake.",S('lake',cam('wide',None),[A('grandpa',0,.8,'creep','sad',ry=90,x=[-1.5,1.5])],time='sunset',vignette=.3)),
L("The dog found it the next day. But by then, Grandpa had stopped coming.",S('lake',cam('close',0),[A('dogn',0,0,'sit','sad')],time='sunset',vignette=.4,sfx=[['wah',.4]])),
L("For five years he waited on that dock. Guarding a watch for a man who forgot.",S('lake',cam('wide',None),[A('dogn',0,.4,'sit','sad',ry=20)],time='night',vignette=.5,sfx=['heartbeat'])),
L("I looked into his eyes. He wasn't angry. He just missed him. That was all.",S('lake',cam('close',0),[A('dogn',0,0,'sit','sad')],time='sunset',vignette=.3,sfx=[['wah',.4]])),
L("Grandpa was probably on his porch right now. Staring at the lake. Thinking about his watch.",S('lake',cam('mid',None),[A('grandpa',0,0,'sit','sad',ry=20)],time='sunset',vignette=.3)),
L("I knelt. I put my hand on his head. I'll take it to him, I whispered. Today.",S('lake',cam('mid',None),[A('me',-1,0,'hug','love',ry=80),A('dogn',.9,.1,'sit','happy',ry=-70)],time='sunset',fx='hearts',sfx=['sparkle'])),
L("Ding! His tail went crazy. He barked. And the whole bus barked back.",bus(cam('wide',None),[A('dogn',0,1,'jump','laugh'),A('me',-2,.2,'cheer','laugh',ry=30),A('owl',2,-.4,'cheer','laugh',ry=-30)],fx='confetti',sfx=['bark','cheer'])),
# ---- 6
stopn(6),
L("The bus rolled to a stop. The doors opened. And nobody got on. Not one animal.",bus(cam('wide',None),[A('me',0,1.6,'idle','scared',ry=180)],vignette=.5,sfx=['door'])),
L("Every seat was empty. Except the one with my name on it.",bus(cam('mid',None),[A('me',-1.2,.8,'idle','scared',ry=40)],[O('chair',1.4,-.6,color='#3f8f5a'),O('paper',1.4,-.2,text='SAM',y=1.2,scale=.5)],vignette=.5,sfx=['heartbeat'])),
L("And somebody was sitting in it. A boy. Asleep. With his head against the window.",bus(cam('mid',None),[A('me',-1.5,.8,'idle','shock',ry=50),A('me2',1.4,-.2,'sit','sleepy',ry=-40)],[O('chair',1.4,-.6,color='#3f8f5a')],vignette=.6,sfx=['riser'])),
L("It was me.",bus(cam('face',0,'zoom'),[A('me',0,0,'freeze','shock',noblink=1)],vignette=.7,flash=1,shake=.5,sfx=['boom'],big=dict(text='IT WAS ME',size=130)),post=.4),
L("He looked so small. Muddy sneakers. Messy hair. Breathing slowly.",bus(cam('close',0),[A('me2',0,0,'sit','sleepy')],[O('chair',0,-.6,color='#3f8f5a')],vignette=.5,sfx=['heartbeat'])),
L("And he was smiling in his sleep. Just a little. Like he knew somebody would come.",bus(cam('mid',None),[A('me2',0,0,'sit','happy',ry=10)],[O('chair',0,-.6,color='#3f8f5a')],vignette=.4,sfx=['sparkle'])),
L("Oh no. The mitten. The tooth. The balloon. The voice. The watch. All mine.",bus(cam('mid',0),[A('me',0,0,'idle','shock')],vignette=.5,sfx=['tick',['tick',.5],['tick',1.0]])),
L("Everything I ever lost. It had all been waiting here. And so had I.",bus(cam('wide',None,'pull'),[A('me',0,1.4,'idle','sad')],vignette=.5,sfx=[['wah',.5]])),
L("The hare took off his hat. Sam, he said. Somebody has to carry you home.",bus(cam('close',0),[A('hare',0,0,'sit','sad')],vignette=.35,sfx=['ding']),who='hare'),
L("You've been lost the longest. You stopped believing anyone was looking for you.",bus(cam('mid',None),[A('hare',1.2,0,'sit','sad',ry=-35),A('me',-1.2,.6,'idle','sad',ry=40)],vignette=.35),who='hare'),
L("Mom was looking. Dad was looking. Even a goose was looking.",S('kitchen',cam('wide',None),[A('mom',-1.4,0,'idle','sad',ry=30),A('baker',1.4,0,'idle','sad',ry=-30)],time='night',vignette=.4,sfx=[['wah',.4]])),
L("I reached up. I grabbed the bell cord. And I pulled it for myself.",bus(cam('close',0),[A('me',0,0,'pointup','neutral')],vignette=.3,sfx=['riser'])),
L("Ding.",bus(cam('face',0),[A('me',0,0,'idle','happy')],vignette=.2,flash=1,sfx=['ding','sparkle']),post=.6),
L("I woke up in my own bed. My room. My pillow. Sunlight everywhere.",S('room',cam('mid',None),[A('me',-.4,-.2,'sit','sleepy',y=.75,ry=20)],[O('bed',0,.4)],time='day',flash=1,sfx=['pop','ding'])),
L("The house smelled like pancakes. Just like the bus. Mom's kitchen had been driving me home the whole time.",S('kitchen',cam('wide',None),[A('mom',0,0,'idle','happy')],[O('table',1.8,-.4)],time='inside',fx='sparkle',sfx=['ding'])),
L("Mom! Breakfast! she called. And I cried. And ran down the stairs. Fast.",S('kitchen',cam('mid',None),[A('mom',-1,0,'idle','happy',ry=40),A('me',1.2,0,'hug','love',ry=-60)],time='inside',fx='hearts',sfx=['sparkle'])),
L("Later, I checked my pockets. A red mitten. A gold coin. A balloon string.",S('room',cam('close',0),[A('me',0,0,'hold','shock',hold=dict(o='coin',scale=.5,y=1.2,z=1.15))],time='day',sfx=['ding'])),
L("And on the pillow, a tiny top hat. With a little note.",S('room',cam('mid',None),[A('me',-1,0,'idle','scared',ry=40)],[O('tophat',1.3,.6,scale=.6,y=.6)],time='spooky',vignette=.4,sfx=['boom'])),
L("It said: Rule nine.",S('room',cam('close',0,'zoom'),[A('me',0,0,'hold','scared',hold=dict(o='paper',text='RULE 9',ink='#b3202a',scale=.52,y=1.62,z=1.15))],time='spooky',vignette=.55,sfx=['heartbeat','riser'],big=dict(text='RULE 9',size=150))),
L("So what do I do? A, read rule nine? Or B, throw the hat away?",S('room',cam('mid',0),[A('me',0,0,'shrug','scared')],time='spooky',vignette=.4,sfx=['tick',['tick',.6],['tick',1.2]],big=dict(text='A or B?',color='#ffd23f',size=130))),
L("Tell me in the comments. Your answer decides part three.",S('room',cam('close',0),[A('me',0,0,'point','smug')],time='day',sfx=['ding'],big=dict(text='PART 3?',color='#ffd23f',size=130)),post=1.2),
]
ix=lambda t: next(i for i,l in enumerate(X) if l['say'].startswith(t))
save('2027-01-03_town_long',dict(format='long',narrator=dict(speed=1.05),chapter0='Rule eight',title="Part 2: I Rode The Bus Of Lost Things (Rule Eight)",topic="Long part 2: Sam rides the hare's bus and returns five lost things from his childhood (mitten, tooth, balloon, voice, watch); the last lost thing is himself asleep in bed; he rings the bell for himself and wakes; a tiny top hat with Rule nine is on his pillow",mood='spooky',twist=ix('It was me.'),thumb=dict(line="You've been lost",text='LOST FOREVER?',dt=1.2),
 music_changes=[[1,'spooky'],[9,'spooky'],[ix('The bus squealed'),'sweet'],[ix('I pulled the cord. Ding! The mitten'),'silly'],[ix('Stop two.'),'sweet'],[ix('I burst out'),'silly'],[ix('Stop three.'),'silly'],[ix('She flew all'),'sweet'],[ix('Stop four.'),'spooky'],[ix('The cat walked'),'sweet'],[ix('Badly.'),'silly'],[ix('Stop five.'),'sweet'],[ix('Ding! His tail'),'silly'],[ix('Stop six.'),'spooky'],[ix('Mom was looking'),'sweet'],[ix('Ding.'),'silly'],[ix('And on the pillow'),'spooky']],
 silence=[ix('It was me.'),ix('Ding.')],publish_at='2027-01-03T19:00:00Z',
 description="""Last time, Sam boarded the hare's bus and found Rule 8. This time, we find out what the bus is really for.

Rule eight: ring the bell for anything lost, and carry it home. But what happens when the last thing on the bus is you?

Did you watch Part 1? Start there: "I Survived 7 Nights In A Town Where Animals Make The Rules".

What should Sam do next: A, read rule nine, or B, throw the hat away? Your comments decide part three.

{CHAPTERS}

Original fictional story. Blocky 3D animation and voices made with AI and code.""",
 tags=['in this town','part 2','rule eight','the bus of lost things','scary story','heartwarming story','animated story','storytime','3d animation','blocky animation','cartoon story','plot twist','talking animals','animation','story with a twist'],caption="Rule eight: ring the bell for anything lost.",cast=cast),X)
