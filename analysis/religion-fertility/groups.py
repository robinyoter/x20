import pandas as pd, numpy as np, json, sys
f=pd.read_pickle('women40.pkl')
LO,HI=int(sys.argv[1]),int(sys.argv[2])
f=f[(f.year>=LO)&(f.year<=HI)].copy()
d=f.denom_7222; o=f.other; r=f.relig; blk=f.race==2
prot=r.isin([1,11,13])
bapt=d.isin([10,11,12,13,14,15,18])|((f.year==2024)&(f.denom==1))
meth=d.isin([20,21,22,23,28])|((f.year==2024)&(f.denom==2))
luth=d.isin([30,31,32,33,34,35,38])|((f.year==2024)&(f.denom==3))
pres=d.isin([40,41,42,43,48])|((f.year==2024)&(f.denom==4))
oth=lambda *c: prot&o.isin(c)
G={
 'Catholic':r==2,'None (unaffiliated)':r==4,'Jewish':r==3,'Jewish: Orthodox':(r==3)&(f.jew==1),'Jewish: Conservative':(r==3)&(f.jew==2),'Jewish: Reform':(r==3)&(f.jew==3),
 'Muslim':r==9,'Buddhist':r==6,'Hindu':r==7,'Orthodox Christian':r==10,'Other religion':r.isin([5,8,12]),
 'Protestant (all)':prot,
 'SBC':prot&(d==14),'ABC-USA':prot&(d==11),'Am. Baptist Assn':prot&(d==10),'National Baptist (12,13)':prot&d.isin([12,13]),'Other Baptist':prot&(d==15),'Baptist DK':prot&(d==18),
 'Baptist white/non-Black':prot&bapt&~blk,'Baptist Black':prot&bapt&blk,
 'AME':prot&(d==20),'AMEZ':prot&(d==21),'Methodist Black':prot&meth&blk,'UMC':prot&(d==22),'Methodist non-Black':prot&meth&~blk,
 'ELCA (30,31,35)':prot&d.isin([30,31,35]),'LCMS':prot&(d==32),'WELS':prot&(d==33),'Other Lutheran':prot&(d==34),'Lutheran all':prot&luth,
 'PCUSA (40,41,43)':prot&d.isin([40,41,43]),'Other Presbyterian (42)':prot&(d==42),'Presbyterian all':prot&pres,
 'Episcopal':prot&((d==50)|((f.year==2024)&(f.denom==5))),
 'Nondenominational':(prot&((d==70)|((f.year==2024)&(f.denom==7))))|(r==13),
 'Christian (no denom given)':(r==11)&d.isna(),
 'Assemblies of God':oth(12,66),'Church of Christ':oth(35),'LDS':oth(59,60,62,64),'Community of Christ (RLDS)':oth(61,157),
 "Jehovah's Witnesses":oth(58),'Seventh-day Adventist':oth(77),'Nazarene':oth(65,18),'Pentecostal (generic)':oth(68,67,69,103,14,138,218,52,102,154),
 'COGIC':oth(37),'Church of God (unspec.)':oth(36,90),'CoG of Prophecy':oth(5,121),'Mennonite':oth(63,115),'Amish':oth(111),'Hutterite':oth(222),
 'Brethren':oth(20,23,100,120),'Quaker':oth(54,70),'UCC':oth(81,72),'Disciples':oth(44,49,25),'Christian Church (first christian)':oth(51,31),'Unitarian':oth(80)|((r==5)&o.isin([80])),
 'Christian Science':oth(33),'Free Will Baptist':oth(16),'Missionary Baptist':oth(93),'Primitive Baptist':oth(133),'Wesleyan/Pilgrim':oth(83,84,57),'Free Methodist':oth(13),
 'Covenant':oth(42,91,92,94),'CMA':oth(9),'Christian Reformed':oth(32),'Reformed (Dutch/other)':oth(43,71,46,50,89),'Salvation Army':oth(76),'Foursquare':oth(53),'Moravian':oth(8),
 'Congregationalist':oth(40),'Independent/Bible':oth(24,3,134,109,110),'Evangelical Free':oth(47),'Vineyard':oth(176),'Calvary Chapel':oth(125,208),'Holiness (generic)':oth(56,79,21,38,78),
 'Worldwide CoG':oth(113),'Apostolic Christian':oth(107),'Evangelical (generic)':oth(45),'Community church':oth(41),
}
rows=[]
for k,m in G.items():
    s=f[m.fillna(False)]
    if len(s)==0: rows.append((k,0,None,None,None));continue
    rows.append((k,len(s),round(np.average(s.childs,weights=s.w),2),round(np.average(s.childs>=4,weights=s.w)*100,1),round(s.age.median())))
out=pd.DataFrame(rows,columns=['group','n','mean','pct4','age_med'])
print(out.to_string(index=False))
out.to_csv(f'groups_{LO}_{HI}.csv',index=False)
