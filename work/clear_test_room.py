import json
p='data/rooms.json'
try:d=json.load(open(p,encoding='utf-8-sig'))
except Exception:d={}
print('Removing QA rooms',list(d.keys()))
for k in ['29DAA7','96BAE9','6D5FD6','3F7F3F']:d.pop(k,None)
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
