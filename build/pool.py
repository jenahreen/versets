import json,re
exec(open('famous.py').read().split('seen=set()')[0])
DROP={'JHN 1:12','JAS 1:17'}
names={b['id']:b['n'] for b in json.load(open('/home/user/versets/bible.json'))['b']}
def bname(b):
    n=names[b]; n=re.sub(r'^III ','3 ',n); n=re.sub(r'^II ','2 ',n); n=re.sub(r'^I ','1 ',n)
    return {'Psaumes':'Psaume','Cantique':'Cantique des cantiques'}.get(n,n)
rows=[]
lst=[r.strip() for r in T1.split(';')]
seen=set()
for i,r in enumerate(lst):
    if r in seen or r in DROP: continue
    seen.add(r); t=get(r); n=len(re.findall(r'\w+',t))
    tier=1 if i<45 else 2
    b,cv=r.split(' ')
    rows.append((tier,n,r,bname(b)+' '+cv,t))
rows.sort(key=lambda x:(x[0],x[1]))
out=[[r[2],r[3],r[4]] for r in rows]
open('famous.js','w').write('const FAMOUS='+json.dumps(out,ensure_ascii=False)+';')
print(len(out)); print([r[3] for r in rows[:15]])
