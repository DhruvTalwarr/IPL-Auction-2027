from pathlib import Path
p=Path('public/app.js');s=p.read_text(encoding='utf-8')
a=s.index("if(tab==='Auction Sets')return ")
b=s.index("if(tab==='Leaderboard')",a)
new="""if(tab==='Auction Sets')return `<div class=\"heading\"><div><h1>Auction Sets</h1><p>Imported from the supplied PDF. Player order is randomized once within each set when a room is created.</p></div></div><div class=\"grid grid-3\">${(room.setSummary||[]).map(x=>`<div class=\"card\"><span class=\"eyebrow\">${e(x.set)}</span><h3>${x.remaining} players remaining</h3><div class=\"muted\">${x.presented} presented</div></div>`).join('')||'<div class=\"empty\">No auction sets are loaded.</div>'}</div>`;"""
p.write_text(s[:a]+new+s[b:],encoding='utf-8')
