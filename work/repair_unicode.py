from pathlib import Path
bad='\ufffd';dot=chr(0x00b7)
for name in ['data/seed.json','public/app.js','README.md']:
 p=Path(name);s=p.read_text(encoding='utf-8-sig');
 if bad in s: print(name,'replacement chars',s.count(bad));p.write_text(s.replace(bad,f' {dot} '),encoding='utf-8')
