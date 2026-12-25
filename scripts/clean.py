import csv, re, os
R=os.path.expanduser('~/ofed-brief7/raw/'); C=os.path.expanduser('~/ofed-brief7/clean/')
FILES=[('productionofprincipal_bydistricts_0.csv','2014-15 (confirmed: matches the 2014-15 rows of the Statistical Hand Book 2022-23 agriculture table; the portal page title also says 2014-15)'),
 ('production_of_principal_crops_by_districts_2019.csv','2017-18 (confirmed against the Statistical Hand Book 2022-23 agriculture table)'),
 ('production_of_principal_crops_by_districts_2020.csv','2018-19 (confirmed against Tamil Nadu at a Glance 2021, which gives 2018-19 paddy 6132, sugarcane 17096 thousand tonnes)')]
CROPS=['Paddy','Cholam','Cumbu','Ragi','Maize','Other Cereals','Total Cereals','Total Pulses','Groundnut','Gingelly','Sugarcane','Cotton']
NAME={'Thiruvallur':'Tiruvallur','Thoothukkudi':'Thoothukudi','The Nilgiris':'Nilgiris','Thiruvarur':'Tiruvarur'}
log=[];dist=[];tot=[]
for f,yr in FILES:
    r=list(csv.reader(open(R+f,encoding='utf-8-sig')));h=r[0]
    log.append((f,'year label',f'set year = {yr}'))
    log.append((f,'columns','renamed 24 verbose headers to crop + production_tonnes / pct_of_state (12 crops); reshaped wide -> long (one row per year, district, crop)'))
    for x in r[1:]:
        name=x[1].strip()
        if x[0]=='Total':
            for i,c in enumerate(CROPS):
                tot.append([yr.split(' ')[0],c,x[2+2*i],x[3+2*i]])
            log.append((f,'totals row',f'"{name}" row moved out of district data into state_totals.csv'));continue
        new=NAME.get(name,name)
        if new!=name: log.append((f,'district name',f'"{name}" -> "{new}"'))
        for i,c in enumerate(CROPS):
            dist.append([yr.split(' ')[0],new,c,x[2+2*i],x[3+2*i]])
# numeric check
for row in dist: float(row[3]);float(row[4])
w=lambda n,hd,rows:csv.writer(open(C+n,'w',newline='')).writerows([hd]+rows)
w('district_crop_long.csv',['year','district','crop','production_tonnes','pct_of_state'],dist)
w('state_totals.csv',['year','crop','production_tonnes','pct_of_state'],tot)
# findings
seen=set()
for f,y in FILES:
    r=list(csv.reader(open(R+f)))[1:]
    for x in r:
        if x[0]=='Total':continue
        p=[float(x[2+2*i]) for i in range(12)]
        if p[0]+p[1]+p[2]+p[3]+p[4]+p[5]>0 and abs(sum(p[:6])-p[6])>1+0.01*p[6]:
            log.append((f,'FLAG (not changed)',f'{x[1]}: six cereals sum {sum(p[:6]):.0f} != Total Cereals {p[6]:.0f}'))
        for i in (7,):
            if p[i]!=int(p[i]): log.append((f,'FLAG (not changed)',f'{x[1]}: non-integer Total Pulses {p[i]}'))
csv.writer(open(C+'cleaning_log.csv','w',newline='')).writerows([['source_file','change','detail']]+log)
print(len(dist),len(tot),len(log))

# notes added after checks (kept here so a re-run does not lose them)
open(C+'cleaning_log.csv','a').write("""production_of_principal_crops_by_districts_2020.csv,FLAG (not changed),"'Other Cereals' appears to already include Maize in most districts (Paddy+Cholam+Cumbu+Ragi+Other = Total Cereals in 23 of 31); do not add Maize and Other Cereals together for 2018-19"
all files,FLAG (not changed),Units: columns say tonnes but Cotton is in bales of 170 kg lint; Sugarcane is cane weight; 2014-15 file headers give no unit
ai_check/ai_check.csv,step 6 review,"Tests passed after fixing one error in the test file itself (compared a value to a district name). No data changes were needed"
all files,year labels CORRECTED,"Earlier labels 2018-19 (SHB 2019 file) and 2019-20 (SHB 2020 file) were wrong. State totals match the official 2017-18 and 2018-19 figures instead. All files, charts and the write-up were relabelled 2017-18 and 2018-19"
""")
