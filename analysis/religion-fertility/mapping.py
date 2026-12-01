import json, math
P = json.load(open('pools.json'))
A = json.load(open('arda_groups.json', encoding='utf-8'))
POOL_LABEL = {
 'cath': 'Catholics', 'none': 'Religiously unaffiliated', 'jew': 'Jews (all)', 'jew_cons': 'Conservative Jews', 'jew_ref': 'Reform Jews',
 'muslim': 'Muslims', 'buddhist': 'Buddhists', 'hindu': 'Hindus', 'orthodox': 'Orthodox Christians', 'other_rel': 'Other religions',
 'sbc': 'Southern Baptist Convention', 'abc': 'American Baptist Churches USA', 'aba': 'American Baptist Association', 'nbc': 'National Baptist Conventions',
 'bapt_other': 'Other non-Black Baptists', 'bapt_black': 'Black Baptists', 'ame': 'AME Church', 'meth_black': 'Black Methodists', 'umc': 'United Methodist Church',
 'meth_nonblack': 'Methodists (non-Black)', 'elca': 'ELCA and predecessors', 'lcms': 'Lutheran Church-Missouri Synod', 'wels': 'Wisconsin Synod',
 'luth_cons': 'Conservative Lutherans (LCMS, WELS, other)', 'pcusa': 'Presbyterian Church (USA)', 'episc': 'Episcopalians', 'nondenom': 'Non-denominational',
 'ag': 'Assemblies of God', 'coc': 'Churches of Christ', 'lds': 'Latter-day Saints', 'jw': "Jehovah's Witnesses", 'sda': 'Seventh-day Adventists',
 'naz': 'Church of the Nazarene', 'cog': 'Churches of God (Cleveland / Anderson)', 'ucc': 'United Church of Christ', 'congreg': 'Congregationalists',
 'unitarian': 'Unitarian Universalists', 'pent': 'Pentecostals', 'pent_black': 'Black Pentecostal and Holiness churches', 'holiness': 'Holiness churches',
 'ref_cons': 'Conservative Presbyterian and Reformed', 'mainline_small': 'Smaller mainline churches', 'peace': 'Mennonites, Brethren, Quakers',
 'evan_other': 'Other evangelical churches', 'restor': 'Restorationist churches', 'christ_church': 'Christian Churches',
 'advent': 'Adventist and Sabbatarian churches', 'metaphys': 'Metaphysical churches (Christian Science, Unity, etc.)', 'black_prot': 'Black Protestants',
}


def p4model(mean, c):
    """Share with 4+ children: childless share c, mothers have 1 + Poisson(lambda) children."""
    lam = mean / (1 - c) - 1
    return round((1 - c) * (1 - math.exp(-lam) * (1 + lam + lam * lam / 2)) * 100)


LIT = {
 'amish': dict(m=6.1, p4=p4model(7.2, 1 - 6.1 / 7.2),
   src='Amish women average about 6.1 children (7.2 for married women by age 50): Cory Anderson, Penn State, from records of 263,000 Amish; '
       'Stone, Anderson & Thiehoff 2025 (Demographic Research 52:26) find a total fertility rate just over 6. Share with 4+ estimated from the average.'),
 'plain': dict(m=4.8, p4=p4model(4.8, 0.10),
   src='Estimated from the closest measured plain group: Ohio Amish families average 4.85 children '
       '(Wasao, Anderson & Mpody 2021, Population Studies 75:477). Share with 4+ estimated from the average.'),
 'jew_orth': dict(m=4.1, p4=p4model(4.1, 0.10),
   src='Orthodox Jews ages 40-59 average 4.1 children (Pew Research Center, A Portrait of Jewish Americans, 2013). Share with 4+ estimated from the average.'),
}
ANALOGY = {
 'amish': 'No measured data; estimated from the Amish, a group that likewise largely avoids contraception',
 'plain': 'No measured data; plain Anabaptist estimate',
 'jew_orth': 'No measured data; estimated from Orthodox Judaism',
}
M = {}


def put(kind, key, *codes):
    for c in codes:
        assert c in A, c
        assert c not in M, c
        M[c] = (kind, key)


put('d', 'cath', 'CTH'); put('d', 'nondenom', 'NOND'); put('d', 'sbc', 'SBC'); put('d', 'lds', 'LDS'); put('d', 'umc', 'UMC')
put('d', 'muslim', 'MSLM'); put('d', 'jw', 'JW'); put('d', 'ag', 'AGC'); put('d', 'elca', 'ELCA'); put('d', 'lcms', 'LCMS')
put('d', 'nbc', 'NBC', 'NBCA'); put('d', 'episc', 'EC'); put('d', 'coc', 'CHCH'); put('d', 'sda', 'SDAC'); put('d', 'pcusa', 'PC')
put('d', 'abc', 'ABC'); put('d', 'ame', 'AME'); put('d', 'naz', 'NAZ'); put('d', 'ucc', 'UCC'); put('d', 'hindu', 'HINT')
put('d', 'jew_ref', 'RFRM'); put('d', 'jew_cons', 'CJUD'); put('d', 'wels', 'WELS'); put('d', 'aba', 'ABA')
put('d', 'unitarian', 'UUA'); put('d', 'congreg', 'NACC')
put('l', 'amish', 'AMSH'); put('l', 'jew_orth', 'OJUD')
put('a', 'jew_orth', 'CJ')
put('f', 'jew_ref', 'RJUD'); put('f', 'jew', 'IJUD'); put('f', 'nondenom', 'UMJC', 'AMC', 'ICCC')
put('f', 'buddhist', 'MAHBUD', 'THBUD', 'VAJBUD'); put('f', 'hindu', 'SIKH', 'JAIN', 'ZORO')
put('f', 'other_rel', 'HINYM', 'BFUSA', 'VEDSOC', 'TAO', 'SHNT')
put('f', 'metaphys', 'UNTY', 'NSAC', 'GCNJ', 'SWED', 'CCS', 'LCC'); put('f', 'unitarian', 'AEU')
put('f', 'meth_nonblack', 'GMC', 'XUMC'); put('f', 'cog', 'CGCT', 'CGAI')
put('f', 'pent', 'UPCI', 'PCC', 'OBSC', 'ELIM', 'CGP', 'FOUR', 'IPCC', 'FGAI', 'INTF', 'CCNA', 'FCA', 'CGAF', 'ALJC', 'PFWB', 'CHC', 'CGMA',
    'TCOG', 'COGA', 'FBHCA', 'AFMC')
put('f', 'pent_black', 'CGC', 'PAW', 'CAF', 'UHCA', 'CLGCW', 'CLGPG', 'HGHCLG', 'UHPR', 'CCH')
put('f', 'black_prot', 'CPCA', 'COGSC')
put('f', 'pent_black', 'CGF'); put('f', 'evan_other', 'AEC')
put('f', 'meth_black', 'AMEZ', 'CME', 'UAMEC', 'RZUAP')
put('f', 'bapt_black', 'NMBC', 'PNBC', 'FGB', 'NPBC', 'UAFWBD')
put('f', 'holiness', 'WES', 'FMC', 'SALV', 'CMA', 'CCCU', 'BMC', 'EMC', 'SMC', 'CMC', 'PMC', 'MISS', 'PILM', 'OCG', 'EVCH', 'CUBC', 'UZC')
put('f', 'bapt_other', 'GARB', 'BMAA', 'CW', 'FWB', 'OFWB', 'GAGB', 'NABC', 'VCN', 'IBC', 'RBN', 'ARBC', 'RBC', 'SDB', 'PBA', 'PBED', 'IBAORB',
    'SAORB', 'SRAOTB', 'BMAI')
put('f', 'abc', 'ALBP')
put('f', 'ref_cons', 'PCA', 'EPC', 'ECOP', 'OPC', 'ARPC', 'RPNA', 'BPC', 'FPC', 'RPHP', 'PRC', 'APC', 'CRPC', 'FCS', 'CRC', 'URC', 'PRCA', 'CARC',
    'NERC', 'HRC', 'FRCH', 'RCUS', 'FRC', 'CREC', 'CUMB', 'EAR')
put('f', 'luth_cons', 'NALC', 'LCMC', 'AFLC', 'ELS', 'CLC', 'AALC', 'CLBA', 'ELDNA', 'ELCMNA', 'ILUTHD'); put('f', 'elca', 'LELCA')
put('f', 'episc', 'ACNA', 'APA', 'APCK', 'UECNA', 'EMCH', 'DHC', 'OAC', 'AAC', 'ANCA', 'HCCAR', 'REC', 'ICCEC')
put('f', 'mainline_small', 'CCDC', 'RCA', 'AMAN', 'SCHW', 'MVNO', 'MVSO', 'MVAK', 'UNBR', 'COC', 'NWAP'); put('f', 'congreg', 'CCON', 'CCC')
put('f', 'peace', 'MENN', 'USMB', 'BCC', 'CBR', 'BCA', 'FGC', 'FUM', 'EFCI', 'IYMF', 'FRND', 'CYFR', 'UFM')
put('f', 'evan_other', 'EFCA', 'ECOV', 'GGF', 'IFBC', 'FEC', 'BFC', 'ECC', 'LOCCH', 'SVGC', 'CBC', 'CHGN', 'FEBC', 'VINE', 'CCFC')
put('f', 'restor', 'CCCC', 'ICC')
put('f', 'advent', 'ACC', 'CG7D', 'UCG', 'GCI', 'CHRD', 'CGGC')
put('f', 'orthodox', 'GRK', 'COPT', 'ETHO', 'ARM', 'OCA', 'AOCA', 'SERB', 'EO', 'AACA', 'ROOR', 'MOSC', 'MOC', 'UOC', 'SOCA', 'ROC', 'ACRO', 'ROAA',
    'CGOC', 'BULG', 'MALA', 'KCUSA', 'GOP', 'SROCC', 'ALB', 'HOC', 'BAOC', 'RONA', 'MMTC')
put('f', 'cath', 'PNCC', 'NAORCC', 'OORCC', 'UCTH')
# natural-fertility analogues of the Amish: horse-and-buggy Old Order Mennonites, Hutterites, Laestadian Lutherans
put('a', 'amish', 'HOOMC', 'REIDM', 'STMC', 'MSOOM', 'WMCOI', 'WMCO', 'RIVOOMC', 'OVCOOM', 'PVOO', 'OWMC', 'NOMC', 'STMIG', 'CVMC',
    'SCHG2', 'LHUTT', 'DH', 'SCHG1', 'LLC', 'ALCA')
# other plain / conservative Anabaptist and similar groups
put('a', 'plain', 'CMCO', 'EPMC', 'NFMC', 'MAMF', 'PIMC', 'WFMC', 'KMF', 'MCF', 'BMA', 'WCMF', 'UCMN', 'UCMNG', 'BAMC', 'TAM', 'MAM', 'AAM', 'BAM',
    'MBAM', 'UCAM', 'CBAM', 'SAMC', 'AMNC', 'ADC', 'ACF', 'NNSA', 'HCC', 'NCCAB', 'UAMMEN', 'LFMC', 'MMFE', 'HMF', 'HMFL', 'UMWCF', 'STHMC',
    'BFMC', 'OMCH', 'CGCM', 'WMC', 'RMC', 'OGBB', 'OGBBN', 'OBGO', 'OBGB', 'OBCA', 'OOGBC', 'GBB', 'DUBC', 'OORB', 'ICB', 'BIC', 'ACCA', 'APCF',
    'ACCNE', 'ACCNW', 'GPCAC', 'CACH', 'BRUD')

blank = [c for c in A if c not in M]
print('blank:', len(blank), blank)
out = {}
for c, (kind, key) in M.items():
    if kind in ('d', 'f'):
        v = P[key]
        out[c] = dict(m=v['m'], p4=v['p4'], k=kind, n=v['n'], s=POOL_LABEL[key])
    else:
        v = LIT[key]
        out[c] = dict(m=v['m'], p4=v['p4'], k=kind, s=v['src'] if kind == 'l' else ANALOGY[key] + '. ' + v['src'])
out['__NONE'] = dict(m=P['none']['m'], p4=P['none']['p4'], k='d', n=P['none']['n'], s=POOL_LABEL['none'])
json.dump(out, open('fertility.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(Counter(v['k'] for v in out.values()))
tot = sum(g['size'] for g in A.values())
for k in 'dfla':
    print(k, round(sum(A[c]['size'] for c, v in out.items() if c in A and v['k'] == k) / tot * 100, 1), '% of adherents')
print('blank', round(sum(A[c]['size'] for c in blank) / tot * 100, 2), '%')
print({k: (LIT[k]['m'], LIT[k]['p4']) for k in LIT})
