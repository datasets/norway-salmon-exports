# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n)))
W=L('weekly.csv'); Y={int(r['year']):r for r in L('yearly.csv')}; P=lambda r:float(r['fresh_price_nok_per_kg']); T=lambda r:int(r['fresh_tonnes']); g=lambda y,c:float(Y[y][c])
print('weeks',W[0]['week'],W[-1]['week'],W[-1]['week_end'],len(W)); full=[y for y in Y if Y[y]['full_year']=='true']; print('53 weeks',[y for y in full if Y[y]['weeks']=='53'])
for y in (2000,2012,2016,2021,2025,2026): print(y,Y[y])
print('fresh tonnes 2025/2000',round(g(2025,'fresh_tonnes')/g(2000,'fresh_tonnes'),2),'2026 so far/2000',round(g(2026,'fresh_tonnes')/g(2000,'fresh_tonnes'),2),'2026 so far minus 2025',int(g(2026,'fresh_tonnes')-g(2025,'fresh_tonnes')),'; top years',sorted(((int(Y[y]['fresh_tonnes']),y) for y in Y),reverse=True)[:3],'; first over a million',min(y for y in Y if g(y,'fresh_tonnes')>1e6))
print('price 2025/2000',round(g(2025,'fresh_price_nok_per_kg')/g(2000,'fresh_price_nok_per_kg'),2),'real',round(g(2025,'fresh_price_2025_nok_per_kg')/g(2000,'fresh_price_2025_nok_per_kg'),3))
R=sorted((g(y,'fresh_price_2025_nok_per_kg'),y) for y in full); print('real price lowest, highest',R[0],R[-1],'; 2016',g(2016,'fresh_price_2025_nok_per_kg'))
print('real value 2025/2000',round(g(2025,'export_value_million_2025_nok')/g(2000,'export_value_million_2025_nok'),2)); fz=lambda y:round(100*g(y,'frozen_tonnes')/(g(y,'frozen_tonnes')+g(y,'fresh_tonnes')),1); print('frozen share % 2000, 2025',fz(2000),fz(2025))
S=sorted(W,key=P); print('highest weeks',[(r['week'],P(r)) for r in S[::-1][:4]],'lowest',[(r['week'],r['week_start'],P(r)) for r in S[:3]],'ratio',round(P(S[-1])/P(S[0]),2)); i=next(k for k,r in enumerate(W) if r['week']=='2025-W01'); print('13 weeks after the peak',W[i+13]['week'],P(W[i+13]),round(100*(P(W[i+13])/P(W[i])-1),1),'%')
print('first week at 100+',next(r['week_start'] for r in W if P(r)>=100),'; years with a week over 120',sorted({r['year'] for r in W if P(r)>120}),'; biggest week',max((T(r),r['week'],r['week_start']) for r in W))
print('highest price to 2014',max(P(r) for r in W if int(r['year'])<=2014),'; highest 2016',max(P(r) for r in W if r['year']=='2016'))
def season(a,b):
    q=[P(r)/g(int(r['year']),'fresh_price_nok_per_kg') for r in W if 2016<=int(r['year'])<=2025 and a<=int(r['week_number'])<=b]; return round(100*(sum(q)/len(q)-1),1)
print('price against the year average, 2016-2025, %: weeks 33-40',season(33,40),'; weeks 10-22 (March-May)',season(10,22),'; by 4 weeks',[(a,season(a,a+3)) for a in range(1,52,4)])
print('yearly highs 2016-2025',[Y[y]['highest_week'] for y in range(2016,2026)],'; fresh tonnes 2012/2000',round(g(2012,'fresh_tonnes')/g(2000,'fresh_tonnes'),2),'2024/2012',round(g(2024,'fresh_tonnes')/g(2012,'fresh_tonnes'),2),'2025/2024',round(g(2025,'fresh_tonnes')/g(2024,'fresh_tonnes'),2))
E
```

Printed on 23 December 2026:

```
weeks 2000-W01 2026-W50 2026-12-13 1406
53 weeks [2004, 2009, 2015, 2020]
2000 {'year': '2000', 'weeks': '52', 'full_year': 'true', 'fresh_tonnes': '264469', 'fresh_price_nok_per_kg': '31.67', 'frozen_tonnes': '33319', 'frozen_price_nok_per_kg': '37.36', 'export_value_million_nok': '9620', 'fresh_price_lowest_week': '26.43', 'lowest_week': '2000-W48', 'fresh_price_highest_week': '37.94', 'highest_week': '2000-W19', 'consumer_price_index': '54.8', 'fresh_price_2025_nok_per_kg': '57.79', 'export_value_million_2025_nok': '17555'}
2012 {'year': '2012', 'weeks': '52', 'full_year': 'true', 'fresh_tonnes': '837518', 'fresh_price_nok_per_kg': '27.63', 'frozen_tonnes': '40225', 'frozen_price_nok_per_kg': '29.24', 'export_value_million_nok': '24317', 'fresh_price_lowest_week': '23.99', 'lowest_week': '2012-W39', 'fresh_price_highest_week': '33.11', 'highest_week': '2012-W52', 'consumer_price_index': '68.2', 'fresh_price_2025_nok_per_kg': '40.51', 'export_value_million_2025_nok': '35656'}
2016 {'year': '2016', 'weeks': '52', 'full_year': 'true', 'fresh_tonnes': '819710', 'fresh_price_nok_per_kg': '60.06', 'frozen_tonnes': '20502', 'frozen_price_nok_per_kg': '59.23', 'export_value_million_nok': '50447', 'fresh_price_lowest_week': '49.24', 'lowest_week': '2016-W04', 'fresh_price_highest_week': '73.53', 'highest_week': '2016-W52', 'consumer_price_index': '75.2', 'fresh_price_2025_nok_per_kg': '79.87', 'export_value_million_2025_nok': '67084'}
2021 {'year': '2021', 'weeks': '52', 'full_year': 'true', 'fresh_tonnes': '1047277', 'fresh_price_nok_per_kg': '58.76', 'frozen_tonnes': '23617', 'frozen_price_nok_per_kg': '56.87', 'export_value_million_nok': '62881', 'fresh_price_lowest_week': '46.55', 'lowest_week': '2021-W02', 'fresh_price_highest_week': '71.77', 'highest_week': '2021-W50', 'consumer_price_index': '84.3', 'fresh_price_2025_nok_per_kg': '69.70', 'export_value_million_2025_nok': '74592'}
2025 {'year': '2025', 'weeks': '52', 'full_year': 'true', 'fresh_tonnes': '1101187', 'fresh_price_nok_per_kg': '79.81', 'frozen_tonnes': '30857', 'frozen_price_nok_per_kg': '77.59', 'export_value_million_nok': '90281', 'fresh_price_lowest_week': '60.58', 'lowest_week': '2025-W31', 'fresh_price_highest_week': '125.36', 'highest_week': '2025-W01', 'consumer_price_index': '100', 'fresh_price_2025_nok_per_kg': '79.81', 'export_value_million_2025_nok': '90281'}
2026 {'year': '2026', 'weeks': '50', 'full_year': 'false', 'fresh_tonnes': '1202990', 'fresh_price_nok_per_kg': '77.33', 'frozen_tonnes': '29969', 'frozen_price_nok_per_kg': '73.16', 'export_value_million_nok': '95217', 'fresh_price_lowest_week': '67.31', 'lowest_week': '2026-W27', 'fresh_price_highest_week': '100.40', 'highest_week': '2026-W01', 'consumer_price_index': '', 'fresh_price_2025_nok_per_kg': '', 'export_value_million_2025_nok': ''}
fresh tonnes 2025/2000 4.16 2026 so far/2000 4.55 2026 so far minus 2025 101803 ; top years [(1202990, 2026), (1101187, 2025), (1047277, 2021)] ; first over a million 2021
price 2025/2000 2.52 real 1.381
real price lowest, highest (36.17, 2003) (98.38, 2023) ; 2016 79.87
real value 2025/2000 5.14
frozen share % 2000, 2025 11.2 2.7
highest weeks [('2025-W01', 125.36), ('2024-W15', 123.28), ('2023-W11', 122.88), ('2024-W19', 122.05)] lowest [('2003-W28', '2003-07-07', 17.46), ('2003-W27', '2003-06-30', 17.67), ('2003-W32', '2003-08-04', 18.05)] ratio 7.18
13 weeks after the peak 2025-W14 76.4 -39.1 %
first week at 100+ 2022-04-25 ; years with a week over 120 ['2023', '2024', '2025'] ; biggest week (32385, '2026-W39', '2026-09-21')
highest price to 2014 50.58 ; highest 2016 73.53
price against the year average, 2016-2025, %: weeks 33-40 -11.2 ; weeks 10-22 (March-May) 12.0 ; by 4 weeks [(1, 8.1), (5, 4.7), (9, 11.3), (13, 12.1), (17, 13.5), (21, 10.0), (25, 3.2), (29, -5.5), (33, -11.5), (37, -10.9), (41, -8.0), (45, -5.6), (49, 5.1)]
yearly highs 2016-2025 ['2016-W52', '2017-W01', '2018-W20', '2019-W52', '2020-W01', '2021-W50', '2022-W18', '2023-W11', '2024-W15', '2025-W01'] ; fresh tonnes 2012/2000 3.17 2024/2012 1.16 2025/2024 1.14
```

Not from the data: fillet exports in 2025 are from Statistics Norway's table 08801, all countries added up: fresh fillets (03044100) 149,081,871 kg worth 20,686,242,423 kroner; frozen fillets (03048100) 81,209,611 kg worth 11,626,603,492 kroner; together 230,291 tonnes and 32.3 billion. The same table gives whole fresh farmed salmon (03021411 and 03021419) as 1,097,465 tonnes for calendar 2025, 0.3% below the 1,101,187 here, and whole frozen (03031311 and 03031319) as 30,146 tonnes. "Whole fish", the border price and "final" are from the "About the statistics" section of https://www.ssb.no/en/utenriksokonomi/utenrikshandel/statistikk/eksport-av-laks (customs headings 0302 and 0303, which exclude fillets).
