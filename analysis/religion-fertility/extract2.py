import pandas as pd, sys, json
f=sys.argv[1]; out=sys.argv[2]
cols=['year','denom_7222','region','fund','attend']
r=pd.io.stata.StataReader(f); vl=r.variable_labels()
cols=[c for c in cols if c in vl]
df=pd.read_stata(f,columns=cols,convert_categoricals=False)
df.to_pickle(out+'/gss2.pkl')
r2=pd.io.stata.StataReader(f); lab=r2.value_labels()
labmap={v:{int(k):str(t) for k,t in lab.get(l,{}).items() if k<1e9} for v,l in zip(r2._varlist,r2._lbllist) if v in cols and l}
json.dump(labmap,open(out+'/labels2.json','w'),indent=0)
print(cols, df.shape); print(labmap.get('denom_7222')); print(labmap.get('region'))
print(df['denom_7222'][df['denom_7222']<1e9].value_counts().sort_index().to_string())
