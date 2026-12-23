import pdfplumber
p=pdfplumber.open(r'C:\Users\ASUS\Downloads\TATA_IPL_2027_Auction_List_3rd_December.pdf').pages[0]
for settings in [None, {'vertical_strategy':'text','horizontal_strategy':'text','intersection_tolerance':5,'snap_tolerance':3}]:
    try:
      rows=p.extract_table(settings) if settings else p.extract_table()
      print('settings',settings,'rows',len(rows or []));
      for row in (rows or [])[:5]: print(row)
    except Exception as e: print(e)
print('WORDS',[(w['text'],round(w['x0']),round(w['top'])) for w in p.extract_words()[:90]])
