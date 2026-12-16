import zipfile,sys,csv,xml.etree.ElementTree as ET
T='{urn:oasis:names:tc:opendocument:xmlns:table:1.0}';X='{urn:oasis:names:tc:opendocument:xmlns:text:1.0}';O='{urn:oasis:names:tc:opendocument:xmlns:office:1.0}'
root=ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('content.xml'))
for t in root.iter(T+'table'):
  rows=[]
  for r in t.iter(T+'table-row'):
    rr=int(r.get(T+'number-rows-repeated','1'));cells=[]
    for c in r:
      if c.tag not in (T+'table-cell',T+'covered-table-cell'):continue
      n=int(c.get(T+'number-columns-repeated','1'))
      v=c.get(O+'value') or c.get(O+'date-value') or '\n'.join(''.join(p.itertext()) for p in c.iter(X+'p'))
      cells+= [v]*min(n,200)
    while cells and cells[-1]=='':cells.pop()
    if cells: rows+=[cells]*min(rr,1 if rr>1000 else rr)
  out=sys.argv[2]+'_'+t.get(T+'name').replace('/','_')+'.csv'
  csv.writer(open(out,'w')).writerows(rows);print(out,len(rows))
