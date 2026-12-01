import pandas as pd, numpy as np, json, math
f=pd.read_pickle('women40.pkl'); f=f[(f.year>=2000)].copy()
d=f.denom_7222; o=f.other; r=f.relig; blk=f.race==2
prot=r.isin([1,11,13]); Y24=f.year==2024
bapt=d.isin([10,11,12,13,14,15,18])|(Y24&(f.denom==1))
meth=d.isin([20,21,22,23,28])|(Y24&(f.denom==2))
luth=d.isin([30,31,32,33,34,35,38])|(Y24&(f.denom==3))
pres=d.isin([40,41,42,43,48])|(Y24&(f.denom==4))
O=lambda *c: o.isin(c)
PENT=(12,66,68,67,69,103,14,138,218,52,102,154,53,36,90,5,121)
G={
 'cath':r==2,'none':r==4,'jew':r==3,'jew_cons':(r==3)&(f.jew==2),'jew_ref':(r==3)&(f.jew==3),'jew_orth':(r==3)&(f.jew==1),
 'muslim':r==9,'buddhist':r==6,'hindu':r==7,'orthodox':r==10,'other_rel':r.isin([5,8,12])&~O(33,74,75,82,95,142,164,192,11,29,136,80),
 'prot':prot,'sbc':prot&(d==14),'abc':prot&(d==11),'aba':prot&(d==10),'nbc':prot&d.isin([12,13]),
 'bapt_other':prot&~blk&(d.isin([10,15])|O(16,93,133,197)),'bapt_black':prot&bapt&blk,
 'ame':prot&(d==20),'meth_black':prot&meth&blk,'umc':prot&(d==22),'meth_nonblack':prot&meth&~blk,
 'elca':prot&d.isin([30,31,35]),'lcms':prot&(d==32),'wels':prot&(d==33),'luth_cons':prot&d.isin([32,33,34]),
 'pcusa':prot&d.isin([40,41,43]),'episc':prot&((d==50)|(Y24&(f.denom==5))),
 'nondenom':(prot&((d==70)|(Y24&(f.denom==7))))|(r==13),
 'ag':O(12,66),'coc':O(35),'lds':O(59,60,62,64),'jw':O(58),'sda':O(77),'naz':O(65,18),'cog':O(36,90),
 'ucc':O(81,72),'congreg':O(40),'unitarian':O(80),
 'pent':O(*PENT),'pent_black':blk&O(37,38,39,68,67,69,103,14,138,218,52,56,78,104,154,102),
 'holiness':O(65,18,83,84,57,13,76,56,79,21,9),
 'ref_cons':(prot&(d==42))|O(32,43,71,46,50,89,99),
 'mainline_small':O(81,72,44,49,40,8,54,70,25),
 'peace':O(54,70,20,23,100,120,63,115,8,153),
 'evan_other':O(47,42,91,92,94,24,3,134,109,110,45,125,208,176,41,9,22,117,182,34),
 'restor':O(35,51,31),'christ_church':O(51,31),
 'advent':O(77,113,10,30),
 'metaphys':O(33,74,75,82,95,142,164,192,11,29,136,80),
 'black_prot':prot&blk,
}
def stats(m):
    s=f[m.fillna(False)]
    if len(s)==0: return None
    w=s.w
    return dict(n=int(len(s)),m=round(float(np.average(s.childs,weights=w)),2),p4=round(float(np.average(s.childs>=4,weights=w))*100,1),p0=round(float(np.average(s.childs==0,weights=w))*100,1))
R={k:stats(v) for k,v in G.items()}
for k,v in R.items(): print(f"{k:15s}",v)
json.dump(R,open('pools.json','w'),indent=0)
# model check: P(4+) from mean and childless share, mothers ~ 1+Poisson(lambda)
def p4model(mean,c):
    lam=mean/(1-c)-1
    p=1-math.exp(-lam)*(1+lam+lam*lam/2)
    return (1-c)*p*100
print('\nmodel check (actual vs model with own childless share)')
for k in ['lds','holiness','pent','bapt_black','cath','sbc','none','muslim','ag']:
    v=R[k]; print(k,v['m'],'actual',v['p4'],'model',round(p4model(v['m'],v['p0']/100),1))
