import csv, re, os
R=os.path.expanduser('~/ofed-brief7/raw/'); C=os.path.expanduser('~/ofed-brief7/clean/')
FILES=[('productionofprincipal_bydistricts_0.csv','2014-15 (assumed: file has no year; user said it is the 2014-15 file)'),
 ('production_of_principal_crops_by_districts_2019.csv','2018-19 (assumed: SHB 2019)'),
 ('production_of_principal_crops_by_districts_2020.csv','2019-20 (assumed: SHB 2020)')]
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
