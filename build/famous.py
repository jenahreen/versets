import json,re
B={b['id']:b for b in json.load(open('/home/user/versets/bible.json'))['b']}
T1="JHN 3:16;PSA 23:1;GEN 1:1;JHN 11:35;1JN 4:8;PHP 4:13;LUK 1:37;PSA 119:105;PRO 3:5;MAT 19:14;JHN 14:6;JHN 8:12;JHN 10:11;1TH 5:16-17;EPH 6:1;EXO 20:12;PSA 136:1;PSA 118:24;PSA 46:2;PSA 56:4;JOS 1:9;ISA 41:10;JER 29:11;ROM 8:28;ROM 3:23;ROM 6:23;1JN 4:19;1JN 1:9;MAT 6:33;MAT 22:37;JHN 13:34;JHN 1:1;GEN 1:27;PSA 150:6;MAT 11:28;LUK 2:11;MAT 5:14;MAT 7:7;JHN 14:27;ACT 16:31;HEB 13:8;1PE 5:7;PHP 4:4;PSA 121:2;PSA 27:1;1CO 16:14;COL 3:20;JHN 15:12;LUK 6:31;MAT 18:20;PSA 100:1;1TI 4:12;JHN 11:25;JHN 6:35;JHN 15:5;PSA 139:14;PSA 34:9;PSA 37:5;PRO 3:6;ROM 5:8;EPH 2:8;ISA 40:31;NUM 6:24-26;LAM 3:22-23;MIC 6:8;ECC 3:1;GAL 5:22;EPH 4:32;1CO 13:4;MAT 5:9;MAT 5:8;MAT 4:4;ISA 9:5;1SA 16:7;DEU 6:5;EXO 14:14;PSA 107:1;PSA 118:1;PSA 103:2;PSA 4:9;PRO 17:17;2CO 5:17;2CO 9:7;COL 3:23;JHN 14:15;JHN 16:33;JHN 14:1;JHN 1:12;JHN 10:30;REV 3:20;HEB 11:1;MAT 5:16;MAT 28:20;ROM 12:21;ROM 8:31;ROM 1:16;1JN 3:18;1JN 4:7;PHP 4:6;PSA 145:9;PSA 103:1;PSA 113:3;PSA 117:1-2;PSA 133:1;PSA 147:3;PRO 15:1;PRO 16:3;PRO 18:10;PRO 30:5;JER 33:3;NAM 1:7;PSA 55:23;PSA 91:11;PSA 51:12;PSA 32:8;PSA 9:2;PSA 16:11;PSA 86:5;PSA 95:6;ZEP 3:17;2TI 3:16;JAS 1:17;JAS 1:22;MRK 10:14;LUK 2:14;LUK 18:27;JHN 3:3;MAT 5:44;ACT 1:8;MRK 16:15;ISA 43:1;ISA 26:3;ISA 12:2;HAB 3:18;GAL 6:9;EPH 6:2;DEU 31:6;GEN 28:15;PSA 19:2;PSA 90:12;PSA 62:2;PSA 127:1;MAL 3:6;ZEC 4:6;NEH 8:10;JOS 24:15;ROM 10:9;ROM 15:13;1JN 5:3;HEB 13:5;1PE 1:25;MAT 24:35;ISA 40:8;PSA 119:11;PSA 46:11;PSA 23:4;PSA 23:6;MAT 6:9;MAT 7:12;MAT 22:39;MRK 12:31;GEN 1:31;GEN 9:13;JHN 4:24;ROM 12:12;1TH 5:18;HEB 4:12;PSA 34:2;PSA 30:6;PSA 8:2;REV 21:4;REV 22:20"
TITLE=re.compile(r'(David|Psaume|Cantique|chantres|Asaph|Coré|Salomon|Moïse|montées|Héman|Éthan|Prière|Louange|Hymne|Maskil|cantique)')
def get(r):
    b,cv=r.split(' ');c,vs=cv.split(':');c=int(c)
    a,z=(vs.split('-')+[vs])[:2];a=int(a);z=int(z)
    parts=[]
    for v in range(a,z+1):
        t=B[b]['c'][c-1][v-1]
        if b=='PSA' and v==1 and '\n' in t:
            f,rest=t.split('\n',1)
            if TITLE.search(f) and len(f)<140: t=rest
        parts.append(t)
    return '\n'.join(parts) if b in('PSA','PRO','ISA','LAM') else ' '.join(parts)
seen=set();out=[]
for tier,lst in((1,T1.split(';')[:45]),(2,T1.split(';')[45:])):
    for r in lst:
        r=r.strip()
        if r in seen: continue
        seen.add(r);t=get(r);n=len(re.findall(r'[\w]+',t))
        out.append((tier,n,r,t))
for o in out: print(o[0],o[1],o[2],'|',o[3].replace('\n',' / '))
json.dump([[o[2],o[0]] for o in out],open('/home/user/build/famous.json','w'))
