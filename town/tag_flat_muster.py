"""Muster fuer ein Faceless-Video im 2D-Stil (series='faceless', engine='flat'): 'What If You Got $10 For Every Lie?'"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat_figuren import *
Y='#ffd23f'; G='#59e08a'
CASH=lambda n,**k: dict(text=f'+${n}',color=G,size=170,**k)
save('2027-01-04_what_if_lies',dict(engine='flat',series='faceless',narrator=dict(voice='am_michael',pitch=1.0),title="What If You Got $10 For Every LIE You Hear? 💸 #shorts",topic="What if: ten dollars for every lie told to you; rich in a month but knows every lie; little sister's drawing brings no money",mood='silly',twist=12,
 music_changes=[[9,'sweet'],[13,'silly']],silence=[12],publish_at='2027-01-04T08:00:00Z',
 description="What if you got ten dollars every time somebody lied to you? You'd be rich by Friday. But then you'd know every single lie. Would you keep the money, or switch it off?\n\nOriginal story and animation. Made with code and AI voices.",
 tags=['shorts','what if','what if you','story','animation','animated story','thought experiment','lies','money','funny story','plot twist','storytime'],caption="Ten dollars for every lie. Would you keep it? 💸 #whatif #story #animation #shorts #storytime #plottwist #fyp",cast=CAST2),[
L("What if you got ten dollars, every time somebody lied to you?",S('rays',cam('mid',0,'zoom'),[A('you',0,0,'handsup','shock')],fx='money',setopt=dict(color='#59c97a'),sfx=['boom','ding'],shake=.4,big=dict(text='$10 PER LIE',color=Y))),
L("Monday. Your teacher says, this test will be fun!",S('class',cam('mid',None),[A('prof',-1,0,'cheer','happy'),A('you',1.15,0,'idle',['sleepy','shock'],ry=-20)],sfx=[['ding',2.0]],big=CASH(10,t=2.0))),
L("Your friend texts, I'm five minutes away!",S('room',cam('wide',None),[A('friend',-.1,-1,'lie','sleepy',y=.85),],[O('bed',.1,0,ow=170),O('bubble',.6,-1,y=2.5,text='5 min away!',scale=.9,oh=100)],time='night',sfx=['pop',['ding',1.5]],big=CASH(10,t=1.5))),
L("Grandma says, I'm not mad.",S('kitchen',cam('mid',0),[A('grandma',0,0,'angry','angry')],shake=.5,sfx=['boom',['ding',1.0]],big=CASH(10,t=1.0))),
L("By lunch, you've made four hundred dollars.",S('street',cam('mid',0,'pull'),[A('you',0,0,'dance','laugh')],[O('cash',-1.1,.3),O('cash',1.15,.3)],fx='money',sfx=['cheer'],big=dict(text='$400',color=G))),
L("So you get smart. You visit a used car salesman.",S('city',cam('wide',None),[A('you',-1.5,.5,'walk','smug',x=[-2.6,-1.3]),A('seller',1.5,0,'wave','happy',ry=-20)],[O('car',.3,-1.5,ow=100)],sfx=['whoosh'])),
L("Barely driven! One owner! Runs like new!",S('city',cam('close',0,'zoom'),[A('seller',0,0,'cheer','laugh')],shake=.4,sfx=['ding',['ding',.8],['ding',1.6]],big=CASH(30)),who='seller'),
L("Then you find the jackpot. TV commercials.",S('room',cam('wide',None),[A('you',-.9,.3,'sit','love',ry=20)],[O('sofa',-.9,-.6,ow=130),O('tv',1.35,0,text='BUY!',scale=1.1)],time='night',fx='money',sfx=['siren','ding'],big=dict(text='JACKPOT!',color=Y))),
L("In one month, you're richer than your whole town.",S('beach',cam('wide',None,'rise'),[A('you',0,0,'idle','proud',look_=dict(hat='crown',cape='#b5304a'))],[O('moneybag',-1.35,.2,scale=1.2),O('moneybag',1.35,.2,scale=1.2),O('car',0,-3,color='#ffcf3f')],sfx=['cheer','sparkle'],fx='sparkle',big=dict(text='$1,000,000',color=G))),
L("But now, you know. Every single lie.",S('street',cam('close',0),[A('you',0,0,'idle',['neutral','sad'])],time='sunset',vignette=.4,sfx=['heartbeat'])),
L("Love your haircut! I'm totally fine! Of course I missed you!",S('street',cam('wide',None),[A('friend',-1.5,-.5,'wave','happy',ry=20),A('you',0,.6,'cry','cry'),A('boss',1.55,-.5,'wave','happy',ry=-20)],time='sunset',vignette=.4,sfx=[['ding',.9],['ding',2.0],['ding',3.3]])),
L("Then your little sister hands you a drawing. You're my favorite person, she says.",S('room',cam('mid',None),[A('kid',-1.0,0,'hold','love',ry=20,hold=dict(o='paper',scale=.6,text='YOU')),A('you',1.05,0,'idle','sad',ry=-20)],time='inside',sfx=['pop'])),
L("You wait for the sound.",S('room',cam('face',0,'push'),[A('you',0,0,'freeze','scared',noblink=1)],vignette=.5,sfx=['heartbeat',['heartbeat',1.0]]),post=.9),
L("Nothing. Not one dollar. And it's the best thing you've heard all year.",S('room',cam('mid',None),[A('kid',-.75,0,'hug','love',ry=20),A('you',.85,0,'hug','love',ry=-20)],fx='hearts',sfx=['sparkle'])),
L("So. Would you keep the money? Or switch it off?",S('rays',cam('wide',None),[A('you',0,.3,'shrug','think')],[O('moneybag',-1.35,0,scale=1.1),O('button',1.35,0,scale=1.1)],setopt=dict(color='#6fc3ff'),sfx=['riser'],big=dict(text='KEEP IT OR STOP?',color=Y,size=120))),
])
