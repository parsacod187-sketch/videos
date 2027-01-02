"""Stammfiguren der 2D-Serie. hero = Zuschauer ('you'): weisser runder Kopf, dunkler Haarbueschel, orangefarbener Hoodie."""
from dsl import *
V = lambda v, p=1.0, s=1.0: dict(voice=v, pitch=p, speed=s)
HERO = dict(skin='white', hair='tuft', hairColor='#1f8a8a', shirt='#ff8a2b', hood=1, pants='#3d4a78', shoes='#e5453b', voice=V('am_puck'))
CAST2 = {**folk, 'you': HERO, 'me': HERO, 'buffyou': {**HERO, 'build': 'buff', 'sleeveless': 1}, 'kid': dict(skin='white', build='kid', hair='pigtails', hairColor='#e8a33d', shirt='#ff5fa2', pants='#5ec8ff', lash=1, voice=V('af_bella', 1.18)),
 'friend': dict(skin='brown', hair='curly', hairColor='#2a1c18', shirt='#2ec4b6', pants='#2b2f3d', shoes='#ffffff', voice=V('am_puck', 1.05)), 'prof': dict(skin='light', hair='sides', hairColor='#e6e8f0', glasses=1, stache='#e6e8f0', shirt='#8fc7ff', coat=1, pants='#4a4f63', shoes='#3a2a22', voice=V('am_onyx', .95)),
 'boss': dict(skin='light', hair='bald', belly=1, shirt='#3a3f55', tie='#e5453b', pants='#2b2f3d', shoes='#1f1a24', stache='#4a2e1f', voice=V('am_fenrir', .92)), 'seller': dict(skin='tan', hair='short', hairColor='#1f1a24', shirt='#ffcf3f', tie='#e5453b', pants='#5a3820', shoes='#1f1a24', stache='#1f1a24', voice=V('am_fenrir', 1.05)),
 'dog': dict(kind='dog', scarf='#e5453b', voice=V('am_onyx', .95)), 'cat': dict(kind='cat', voice=V('af_bella', .9)), 'cow': dict(kind='cow'), 'goose': dict(kind='goose'), 'owl': dict(kind='owl'), 'hare': dict(kind='hare'), 'pigeon': dict(kind='pigeon'), 'chicken': dict(kind='chicken')}
