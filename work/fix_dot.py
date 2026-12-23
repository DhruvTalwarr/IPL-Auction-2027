from pathlib import Path
p=Path('public/app.js');s=p.read_text(encoding='utf-8');old="const $=s=>document.querySelector(s),e=s=>String(s??'').replace(/[&<>\"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c])),m=n=>"
new="const $=s=>document.querySelector(s),e=s=>String(s??'').replace(/[&<>\"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c])),dot=String.fromCharCode(183),m=n=>"
if old not in s: raise SystemExit('format helper pattern not found')
p.write_text(s.replace(old,new,1),encoding='utf-8')
