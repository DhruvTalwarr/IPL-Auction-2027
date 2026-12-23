import json
p='data/seed.json';d=json.load(open(p,encoding='utf-8'))
for x in d['retained']:
    if x['nationality']=='Not listed in graphic' and not x['overseas']:
        x['nationality']='India'
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('retained',len(d['retained']),'domestic India',sum(x['nationality']=='India' for x in d['retained']))
