from pathlib import Path
s=Path('public/app.js').read_text(encoding='utf-8')
for key in ['room.history.length} player','room.history.length} outcomes','room.setCount','<span>${t.squadSize}']:
 i=s.find(key);print(key,repr(s[i-70:i+160] if i>=0 else None))
