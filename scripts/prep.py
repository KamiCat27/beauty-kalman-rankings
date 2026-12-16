import csv,re,json
rows=list(csv.reader(open('/tmp/up/sheet_in.csv')));h=rows[0];I={k:i for i,k in enumerate(h)}
good=[r for r in rows[1:] if len(r) in (33,35)]
g=lambda r,k:r[I[k]].strip()
def num(x):
  try: return float(x)
  except: return None
def brand(r):
  d=g(r,'description');p=g(r,'product_name')
  m=re.search(r'navigate each product image (.*?) '+re.escape(p[:25]),d)
  if m: return m.group(1).strip()
  b=g(r,'brand');return '' if b in('NA','Ask A Question','Find your shade') else b
fix=lambda s:s.encode('latin-1','ignore').decode('utf-8','ignore') if 'Ã' in s or 'â' in s else s
rules=[('tinted moisturizer','Tinted Moisturizer'),('foundation','Foundation'),('primer','Face Primer'),('correct','Color Correcting'),('cc','Color Correcting'),('blush','Blush'),('setting powder','Setting Spray & Powder'),('brightener','Concealer'),('cleans','Makeup Remover'),('remover','Makeup Remover')]
bycat={g(r,'product_name'):g(r,'category') for r in good if g(r,'category')}
out={}
for r in good:
  name=fix(g(r,'product_name'));cat=g(r,'category') or bycat.get(g(r,'product_name'))
  if not cat:
    low=name.lower();cat=next((c for k,c in rules if k in low),'Other')
  n=num(g(r,'review_count')) or 0
  if n<=0 or num(g(r,'average_rating')) is None: continue
  link=g(r,'product_link');m=re.search(r'/p/([^?#]+)',link)
  rec=dict(n=name,b=fix(brand(r)),c=cat,p=num(g(r,'price')),a=num(g(r,'average_rating')),k=int(n),
    s=int(num(g(r,'syndicated_review_count')) or 0),r=num(g(r,'recommended_ratio')),u=m.group(1) if m else '')
  key=(cat,name,rec['b'])
  rec["_t"]=dict(pros=g(r,"pros"),cons=g(r,"cons"),best=g(r,"best_uses"),desc=g(r,"description"))
  if key not in out or out[key]["k"]<rec["k"]: out[key]=rec
data=sorted(out.values(),key=lambda d:(d['c'],-d['k']))
json.dump(data,open('/tmp/up/prep_text.json','w'),separators=(',',':'),ensure_ascii=False)
from collections import Counter;print(len(data),Counter(d['c'] for d in data))
# calibration
xs=[d['r'] for d in data];ys=[d['a'] for d in data];ws=[min(d['k'],500) for d in data]
mx=sum(x*w for x,w in zip(xs,ws))/sum(ws);my=sum(y*w for y,w in zip(ys,ws))/sum(ws)
b=sum(w*(x-mx)*(y-my) for x,y,w in zip(xs,ys,ws))/sum(w*(x-mx)**2 for x,w in zip(xs,ws));a=my-b*mx
res=sum(w*(y-a-b*x)**2 for x,y,w in zip(xs,ys,ws))/sum(ws);print('a',a,'b',b,'resid var',res)
print('synd share',sum(d['s'] for d in data)/sum(d['k'] for d in data))
