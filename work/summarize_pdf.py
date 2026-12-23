import pdfplumber
from collections import Counter
src=r'C:\Users\ASUS\Downloads\TATA_IPL_2027_Auction_List_3rd_December.pdf'
with pdfplumber.open(src) as pdf:
  rows=[]
  for i,page in enumerate(pdf.pages,1):
    tb=page.extract_table()
    data=tb[1:]
    for row in data:
      if row and str(row[0]).strip().isdigit(): rows.append((i,row))
  print('COUNT',len(rows),'FIRST',rows[0][1],'LAST',rows[-1][1])
  print('SETS',Counter((r[2] or '').strip() for _,r in rows))
  for i,r in rows[-35:]:print(i,r[0],r[2],r[3],r[4],r[5],r[9],r[18],r[19])

