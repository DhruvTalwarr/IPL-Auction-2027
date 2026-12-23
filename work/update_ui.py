from pathlib import Path
p=Path('public/app.js');s=p.read_text(encoding='utf-8-sig')
repls={
'Retained player records and 2027 auction pool must be uploaded by the host.':'Every room starts with the retained squads from the supplied franchise graphics and all 282 set-coded players from the supplied auction PDF.',
'Waiting for host to load the supplied player records and start. Choose one franchise. Selection locks when the auction starts.':'The supplied retention squads and auction list are preloaded. The host can review the set-coded pool, then start the auction. Choose a franchise; selection locks when bidding begins.',
'JSON or CSV. No official 2027 player list or retention graphics were supplied. Import authoritative records. Loads named retained players alongside the supplied starting squad counts.':'Optional: import a replacement player database as JSON or CSV. The supplied retained rosters and 2027 auction list are already loaded in new rooms.',
'${t.squadSize} players · ${t.openSlots} gaps</span><span>${t.overseasCount} overseas':'${t.squadSize} players · ${t.openSlots} gaps</span><span>${t.retainedCount} retained · ${t.overseasCount} overseas',
'MINI AUCTION · ${room.history.length} player outcomes':'${room.settings.mode.toUpperCase()} AUCTION · ${room.poolCount} pool players · ${room.setCount} sets · ${room.history.length} outcomes',
}
for a,b in repls.items():
 if a not in s: print('NOT FOUND',a[:90])
 s=s.replace(a,b)
p.write_text(s,encoding='utf-8')
