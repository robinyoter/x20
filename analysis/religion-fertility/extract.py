import pandas as pd, sys, json
f=sys.argv[1]; out=sys.argv[2]
cols=['year','sex','age','childs','relig','denom','other','wtssps','wtssall','cohort','race','hispanic','jew']
df=pd.read_stata(f,columns=cols,convert_categoricals=False)
r=pd.io.stata.StataReader(f)
lab=r.value_labels(); vl={}
for v,ln in r._lbllist and zip(r._varlist,r._lbllist) or []:
    pass
df.to_pickle(out+'/gss.pkl')
# value labels per variable
r2=pd.io.stata.StataReader(f); r2._ensure_open() if hasattr(r2,'_ensure_open') else None
names=r2._varlist if hasattr(r2,'_varlist') else None
labmap={}
try:
    for v,l in zip(r2._varlist,r2._lbllist):
        if v in cols and l: labmap[v]={int(k):str(t) for k,t in lab.get(l,{}).items()}
except Exception as e: print('lbl err',e)
json.dump(labmap,open(out+'/labels.json','w'),indent=0)
print(df.shape); print(df.dtypes); print({k:len(v) for k,v in labmap.items()})
