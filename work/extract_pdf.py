import pdfplumber
src=r'C:\Users\ASUS\Downloads\TATA_IPL_2027_Auction_List_3rd_December.pdf'
with pdfplumber.open(src) as pdf:
    with open('work/auction.txt','w',encoding='utf-8') as f:
        for i,page in enumerate(pdf.pages,1):
            f.write(f'\n===== PAGE {i} =====\n')
            f.write(page.extract_text(layout=False) or '[NO TEXT EXTRACTED]')
            f.write('\n')
    print('pages',len(pdf.pages),'chars',[len(p.extract_text() or '') for p in pdf.pages])
