"""Kurzschreibweise fuer Stories (statt JSON von Hand). Beispiel: town/beispiel.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); folk = json.load(open(HERE + '/cast.json'))   # Stammfiguren
def L(say,*shots,**k): return dict(say=say,shots=list(shots),**k)
def S(set='street',cam='full',actors=(),objs=(),**k): return dict(set=set,cam=cam,actors=list(actors),objs=list(objs),**k)
def A(c,x_=0,z_=0,anim='idle',face='happy',ry=0,**k): return {**dict(c=c,x=x_,z=z_,anim=anim,face=face,ry=ry),**k}
def O(o,x_=0,z_=0,**k): return {**dict(o=o,x=x_,z=z_),**k}
def cam(p,on=None,move='push',**k):
    d=dict(p=p,move=move,**k)
    if on is not None:d['on']=on
    return d
def save(slug,meta,lines): json.dump({**meta,'lines':lines},open(f'{HERE}/stories/{slug}.json', 'w'),indent=1,ensure_ascii=False)
