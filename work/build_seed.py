import json,re,pdfplumber
from pathlib import Path
src=Path(r'C:\Users\ASUS\Downloads\TATA_IPL_2027_Auction_List_3rd_December.pdf')
# Names transcribed from the 10 franchise retention graphics supplied with the request.
rosters={
'CSK': [('Akeal Hosein',0,1),('Anshul Kamboj',0,0),('Ayush Mhatre',0,0),('Dewald Brevis',0,1),('Gurjapneet Singh',0,0),('Jack Edwards',1,1),('Jamie Overton',0,1),('Kartik Sharma',0,0),('Liam Livingstone',1,1),('Mukesh Choudhary',0,0),('Noor Ahmad',0,1),('Rahul Chahar',0,0),('Ramakrishna Ghosh',0,0),('Ruturaj Gaikwad',0,0),('Sanju Samson',0,0),('Sarfaraz Khan',0,0),('Shivam Dube',0,0),('Shreyas Gopal',0,0),('Urvil Patel',0,0)],
'GT': [('Anuj Rawat',0,0),('Ashok Sharma',0,0),('Glenn Phillips',0,1),('Gurnoor Brar',0,0),('Harshal Patel',1,0),('Jason Holder',0,1),('Jayant Yadav',0,0),('Jos Buttler',0,1),('Kagiso Rabada',0,1),('Kumar Kushagra',0,0),('Manav Suthar',0,0),('Mohd. Siraj',0,0),('Mohd. Arshad Khan',0,0),('Nishant Sindhu',0,0),('Prasidh Krishna',0,0),('R. Sai Kishore',0,0),('Rahul Tewatia',0,0),('Rashid Khan',0,1),('Sai Sudharsan',0,0),('Shubman Gill',0,0),('Tom Banton',0,1),('Washington Sundar',0,0)],
'DC': [('Ashutosh Sharma',0,0),('Auqib Nabi',0,0),('Axar Patel',0,0),('David Miller',0,1),('KL Rahul',0,0),('Kyle Jamieson',0,1),('Lungisani Ngidi',0,1),('Madhav Tiwari',0,0),('Mukesh Kumar',0,0),('Prithvi Shaw',0,0),('Rishabh Pant',1,0),('Sameer Rizvi',0,0),('Tripurana Vijay',0,0),('Tristan Stubbs',0,1),('Vipraj Nigam',0,0),('Zeeshan Ansari',1,0)],
'MI': [('Arshdeep Singh',1,0),('Ashwani Kumar',0,0),('Corbin Bosch',0,1),('Jasprit Bumrah',0,0),('Mitchell Santner',0,1),('Naman Dhir',0,0),('Quinton de Kock',0,1),('Raghu Sharma',0,0),('Raj Angad Bawa',0,0),('Rohit Sharma',0,0),('Ryan Rickelton',0,1),('Shardul Thakur',0,0),('Sherfane Rutherford',0,1),('Suryakumar Yadav',0,0),('Tilak Varma',0,0),('Will Jacks',0,1)],
'KKR': [('Angkrish Raghuvanshi',0,0),('Anukul Roy',0,0),('Cameron Green',0,1),('Finn Allen',0,1),('Harshit Rana',0,0),('Kartik Tyagi',0,0),('Manish Pandey',0,0),('Prashant Solanki',0,0),('Ramandeep Singh',0,0),('Rinku Singh',0,0),('Rovman Powell',0,1),('Sarthak Ranjan',0,0),('Saurabh Dubey',0,0),('Sunil Narine',0,1),('Tim Seifert',0,1),('Vaibhav Arora',0,0),('Varun Chakaravarthy',0,0)],
'LSG': [('Abdul Samad',0,0),('Aiden Markram',0,1),('Akash Singh',0,0),('Akshat Raghuwanshi',0,0),('Arjun Tendulkar',0,0),('Arshin Kulkarni',0,0),('Ayush Badoni',0,0),('Digvesh Rathi',0,0),('Josh Inglis',0,1),('Kuldeep Yadav',1,0),('Mayank Yadav',0,0),('Mitchell Marsh',0,1),('Mohsin Khan',0,0),('Mukul Choudhary',0,0),('Nicholas Pooran',0,1),('Prince Yadav',0,0),('Sam Curran',1,1),('Shahbaz Ahmed',0,0)],
'PBKS': [('Azmatullah Omarzai',0,1),('Ben Dwarshuis',0,1),('Cooper Connolly',0,1),('Hardik Pandya',1,0),('Harnoor Pannu',0,0),('Harpreet Brar',0,0),('Marco Jansen',0,1),('Marcus Stoinis',0,1),('Musheer Khan',0,0),('Prabhsimran Singh',0,0),('Priyansh Arya',0,0),('Shashank Singh',0,0),('Shreyas Iyer',0,0),('Suryansh Shedge',0,0),('Vishnu Vinod',0,0),('Vyshak Vijaykumar',0,0),('Xavier Bartlett',0,1),('Yash Thakur',0,0),('Yuzvendra Chahal',0,0)],
'RR': [('Aman Rao Perala',0,0),('Brijesh Sharma',0,0),('Dasun Shanaka',0,1),('Dhruv Jurel',0,0),('Donovan Ferreira',0,1),('Jofra Archer',0,1),('Lhuan-Dre Pretorius',0,1),('Manimaran Siddharth',1,0),('Mohd. Shami',1,0),('Nandre Burger',0,1),('Ravi Bishnoi',0,0),('Ravindra Jadeja',0,0),('Riyan Parag',0,0),('Sandeep Sharma',0,0),('Shubham Dubey',0,0),('Sushant Mishra',0,0),('Vaibhav Sooryavanshi',0,0),('Yash Raj Punja',0,0),('Yashasvi Jaiswal',0,0)],
'RCB': [('Abhinandan Singh',0,0),('Bhuvneshwar Kumar',0,0),('Devdutt Padikkal',0,0),('Jacob Duffy',0,1),('Jitesh Sharma',0,0),('Jordan Cox',0,1),('Josh Hazlewood',0,1),('Kanishk Chouhan',0,0),('Krunal Pandya',0,0),('Nuwan Thushara',0,1),('Phil Salt',0,1),('Rajat Patidar',0,0),('Rasikh Dar',0,0),('Romario Shepherd',0,1),('Suyash Sharma',0,0),('Tim David',0,1),('Venkatesh Iyer',0,0),('Virat Kohli',0,0),('Yash Dayal',0,0)],
'SRH': [('Abhishek Sharma',0,0),('Aniket Verma',0,0),('Brydon Carse',0,1),('Eshan Malinga',0,1),('Harsh Dubey',0,0),('Heinrich Klaasen',0,1),('Ishan Kishan',0,0),('Khalil Ahmed',1,0),('Krains Fuletra',0,0),('Nathan Ellis',1,1),('Nitish Kumar Reddy',0,0),('T. Natarajan',1,0),('Pat Cummins',0,1),('Praful Hinge',0,0),('Salil Arora',0,0),('Sakib Hussain',0,0),('Shivang Kumar',0,0),('Smaran Ravichandran',0,0)]
}
# Exact PDF table order is retained; its Set No. and code are authoritative auction sequence.
players=[]
with pdfplumber.open(src) as pdf:
  for page in pdf.pages:
    for r in (page.extract_table() or [])[1:]:
      if not r or len(r)<20 or not str(r[0]).strip().isdigit(): continue
      code=(r[2] or '').strip(); full=' '.join(x.strip() for x in (r[3],r[4]) if x and x.strip()); country=(r[5] or '').strip();special=(r[9] or '').strip();bowl=(r[11] or '').strip();
      prefix=code.rstrip('0123456789')
      labels={'BA':'Batter','AL':'All-rounder','WK':'Wicketkeeper','FA':'Fast bowler','SP':'Spin bowler','UBA':'Uncapped batter','UAL':'Uncapped all-rounder','UWK':'Uncapped wicketkeeper','UFA':'Uncapped fast bowler','USP':'Uncapped spin bowler'}
      role=labels.get(prefix,special.title() or 'Player')
      if prefix in ('FA','UFA') and 'spin' in bowl.lower(): role='Spin bowler'
      if prefix in ('FA','UFA') and 'fast' in bowl.lower(): role='Fast bowler'
      base=float((r[19] or '0').replace(',',''))/100
      team=(r[16] or '').strip(); matches=(r[17] or '').strip(); experience=f"IPL 2026: {matches} matches"+(f" ({team})" if team else '') if matches else (f"IPL 2026 team: {team}" if team else '')
      players.append({'listNo':int(r[0]),'setNo':int(r[1]),'setCode':code,'set':f'{code} · {labels.get(prefix,special.title() or "Players")}', 'name':full,'nationality':country,'role':role,'specialism':special,'battingStyle':(r[10] or '').strip(),'bowlingStyle':bowl,'experience':experience,'basePrice':round(base,2),'overseas':country.lower()!='india','retained':False,'cappedStatus':(r[18] or '').strip(),'association':(r[6] or '').strip(),'dateOfBirth':(r[7] or '').strip(),'ageAtListing':(r[8] or '').strip()})
def norm(x):return re.sub(r'[^a-z0-9]','',x.casefold())
# Player aliases appearing with initials/short forms on graphics.
alias={'klrahul':['klrahul'],'mohdsiraj':['mohammedsiraj','mohdsiraj'],'mohdarshadkhan':['mohammedarshadkhan','mohdarshadkhan'],'rsai kishore':['rsai kishore'],'rsai kishore':['r sai kishore'],'r sai kishore':['rsai kishore'],'mohdshami':['mohammedshami','mohdshami'],'khalilahmed':['khaleelahmed','khalilahmed'],'auqibnabi':['auqibnabi','auqibnabidar']}
lookup={norm(p['name']):p for p in players}
# Set up retained records. The graphics provide name, franchise, traded and overseas flags only.
retained=[]
for team,rows in rosters.items():
  for name,traded,overseas in rows:
    key=norm(name);p=lookup.get(key)
    if not p:
      for v in alias.get(key,[]):
        if norm(v) in lookup:p=lookup[norm(v)];break
    retained.append({'name':name,'team':team,'set':'Retained squad','role':p['role'] if p else 'Not listed in graphic','nationality':p['nationality'] if p else 'Not listed in graphic','battingStyle':p['battingStyle'] if p else '', 'bowlingStyle':p['bowlingStyle'] if p else '', 'experience':p['experience'] if p else '', 'overseas':bool(overseas),'retained':True,'traded':bool(traded),'retentionPrice':None})
retkeys={norm(x['name']) for x in retained}
# Exclude any listed retained names from the auction pool, even if the PDF also contains them.
filtered=[p for p in players if norm(p['name']) not in retkeys]
# Count report supports manual cross-check against supplied open-slot figures.
team_counts={k:sum(x['team']==k for x in retained) for k in rosters}
print('PDF_PLAYERS',len(players),'POOL_AFTER_RETAINED_EXCLUSION',len(filtered),'SET_COUNT',len(set(x['setCode'] for x in filtered)))
print('RETENTION_COUNTS',team_counts)
print('OVERLAPS',[p['name'] for p in players if norm(p['name']) in retkeys])
Path('data').mkdir(exist_ok=True)
Path('data/seed.json').write_text(json.dumps({'sourcePdf':src.name,'sourceImages':['photo_6332186596962145991_y.jpg','photo_6332186596962145992_y.jpg','photo_6332186596962145993_y.jpg','photo_6332186596962145989_y.jpg','photo_6332186596962145990_y.jpg','photo_6332186596962145988_y.jpg','photo_6334417574774379516_y.jpg','photo_6334417574774379515_y.jpg','photo_6334417574774379514_y.jpg','photo_6334417574774379513_y.jpg'],'retained':retained,'players':filtered,'sourcePlayerCount':len(players)},ensure_ascii=False,indent=2),encoding='utf-8')
