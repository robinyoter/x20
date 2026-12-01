import pandas as pd, numpy as np, json
B=1e9
a=pd.read_pickle('gss.pkl'); b=pd.read_pickle('gss2.pkl')
df=pd.concat([a,b.drop(columns=['year'])],axis=1)
for c in df.columns:
    if c!='year': df.loc[df[c]>B,c]=np.nan
w=df['wtssps'].where(df['wtssps'].notna(),df['wtssall'])
df['w']=w
print('weights missing by year', df.groupby('year')['w'].apply(lambda s:s.isna().mean()).round(2).to_dict())
f=df[(df.sex==2)&(df.age>=40)&df.childs.notna()].copy()
print('women40+ total',len(f))
for lo,hi in [(1972,2024),(1990,2024),(2000,2024),(2008,2024),(2014,2024)]:
    s=f[(f.year>=lo)&(f.year<=hi)]
    print(lo,hi,len(s),'mean',round(np.average(s.childs,weights=s.w),2),'4+',round(np.average(s.childs>=4,weights=s.w)*100,1),'agemed',s.age.median())
f.to_pickle('women40.pkl')
