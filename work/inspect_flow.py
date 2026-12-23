from pathlib import Path
s=Path('public/app.js').read_text(encoding='utf-8')
for key in ['function teamCard','function hostControls','function main()','function render()']:
 i=s.index(key);print('\n',key,'\n',s[i:i+1100])
