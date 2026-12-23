from pathlib import Path
p=Path('public/app.js');s=p.read_text(encoding='utf-8-sig');bad='\ufffd';dot=chr(0x00b7)
s=s.replace(bad,f' {dot} ')
s=s.replace('${room.settings.mode.toUpperCase()} AUCTION · ${room.history.length} player outcomes','${room.settings.mode.toUpperCase()} AUCTION ${dot} ${room.poolCount} pool players ${dot} ${room.setCount} sets ${dot} ${room.history.length} outcomes')
s=s.replace('${t.squadSize} players · ${t.openSlots} gaps</span><span>${t.overseasCount} overseas','${t.squadSize} players ${dot} ${t.openSlots} gaps</span><span>${t.retainedCount} retained ${dot} ${t.overseasCount} overseas')
p.write_text(s,encoding='utf-8')
p=Path('data/seed.json');s=p.read_text(encoding='utf-8');s=s.replace('Khalil Ahmed','Khaleel Ahmed');p.write_text(s,encoding='utf-8')
