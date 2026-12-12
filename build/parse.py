import re,glob,json,os
files=sorted(glob.glob('/tmp/src/lsg/p.sfm/*.sfm'))
books=[]
KEEP_LINE={'q','p','m','b','li','pi','q1','q2','qs','nb','pm','pmo','mi'}
for f in files:
    num=int(re.search(r'UBS-(\d+)-',f).group(1)); code=re.search(r'-(\w+)\.p\.sfm',f).group(1)
    if num==0 or code in('INT',) : continue
    t=open(f,encoding='utf-8').read()
    name=re.search(r'\\toc2 (.+)',t) or re.search(r'\\h (.+)',t)
    name=name.group(1).strip()
    t=re.sub(r'\\x .*?\\x\*','',t,flags=re.S)
    t=re.sub(r'\\f .*?\\f\*','',t,flags=re.S)
    chapters=[];cur=None;vnum=None
    for line in t.split('\n'):
        m=re.match(r'\\(\w+)\s?(.*)',line)
        if not m:
            continue
        mk,rest=m.group(1),m.group(2)
        if mk=='c':
            chapters.append([]);cur=chapters[-1];vnum=None;continue
        if cur is None: continue
        if mk=='v':
            mm=re.match(r'(\d+)(?:-\d+)?\s*(.*)',rest)
            vnum=int(mm.group(1))
            if vnum<=len(cur) and cur[vnum-1]:
                m2=re.match(r'(\d+)\s*(.*)',mm.group(2))
                if m2:
                    print('fix',code,len(chapters),vnum,'->',str(vnum)+m2.group(1));vnum=int(str(vnum)+m2.group(1));mm=re.match(r'(.*)()',m2.group(2))
                    while len(cur)<vnum: cur.append('')
                    cur[vnum-1]=mm.group(1);continue
                else: print('DUP',code,len(chapters),vnum)
            while len(cur)<vnum: cur.append('')
            cur[vnum-1]=mm.group(2);continue
        if mk in KEEP_LINE and vnum is not None:
            # \q starts a new poetic line within current verse
            if rest.strip():
                sep='\n' if mk.startswith('q') else ' '
                cur[vnum-1]=(cur[vnum-1]+sep+rest) if cur[vnum-1] else rest
            elif mk.startswith('q') and cur[vnum-1]:
                cur[vnum-1]+='\n'
            continue
        if mk in('s','r','d','ms1','ms2','mr','mte9','rem','cl'):
            if mk!='d': pass
            continue
    def clean(s):
        s=re.sub(r'\\\+?\w+\*?','',s)
        s=re.sub(r'[ \t]+',' ',s)
        s=re.sub(r' *\n *','\n',s)
        s=re.sub(r'\n+','\n',s).strip()
        return s
    chapters=[[clean(v) for v in ch] for ch in chapters]
    books.append({'id':code,'n':name,'c':chapters})
print('empty',[(b['id'],ci+1,vi+1) for b in books for ci,ch in enumerate(b['c']) for vi,v in enumerate(ch) if not v][:40]);print(len(books),sum(len(v) for b in books for v in b['c']))
json.dump({'src':'Louis Segond 1910, domaine public','b':books},open('/home/user/versets/bible.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize('/home/user/versets/bible.json'))
B={b['id']:b for b in books}
for b,c,v in [('PSA',23,1),('JHN',3,16),('GEN',1,1),('PSA',56,4),('JHN',11,35),('PRO',3,5),('MAT',19,14),('JHN',14,6),('1TH',5,16)]:
    print(b,c,v,repr(B[b]['c'][c-1][v-1]))
print([ (b['id'],b['n']) for b in books])
