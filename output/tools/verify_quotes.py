import re,sys,subprocess,functools
sys.path.insert(0,'output/tools')
import pdfplumber
from case_lines import page_paragraphs
pdf=pdfplumber.open('data/cases/A2_case_material_2026.pdf')
@functools.lru_cache(None)
def paras(p): return page_paragraphs(pdf,p)
norm=lambda s: re.sub(r'[^a-z0-9 ]','',s.lower().replace('’',"'").replace("'",'')).split()
t=open(sys.argv[1]).read()
t=t[t.index('## Results'):t.index('## Discussion')]
for inner in ['"rescued"','"crazy."','"well"','"mental-case"','"sick"','"schizophrenic,"','"Health and Wellness Guru"','"Schizophrenia"']:
    t=t.replace(inner,"'"+inner[1:-1]+"'")
# pair quotes sequentially
spans=[];pos=[i for i,c in enumerate(t) if c=='"']
for a,b in zip(pos[0::2],pos[1::2]): spans.append((a,b,t[a+1:b]))

bad=0;n=0
for m in re.finditer(r'\(([A-Z][^(),]*), (\d+), (\d+), (\d+), (\d+)\)',t):
    n+=1
    name,case,p,pa,li=m.group(1),*map(int,m.groups()[1:])
    qs=[q for a,b,q in spans if b<m.start() and b>m.start()-400]
    if not qs: print('NOQUOTE',m.group(0)); bad+=1; continue
    q=qs[-1].split('...')[0]
    w=norm(q)[:4]
    if not w: print('EMPTY',m.group(0)); continue
    try:
        para=paras(p)[pa-1]
    except IndexError:
        print('NOPARA',m.group(0)); bad+=1; continue
    line=norm(para[li-1]) if li-1<len(para) else []
    nxt=norm(' '.join(para[li-1:li+1])) if li-1<len(para) else []
    s=' '.join(nxt)
    if not line or w[0] not in line or ' '.join(w) not in s:
        # try to locate correct line
        found=[]
        for pi,pp in enumerate(paras(p),1):
            for lj in range(len(pp)):
                if ' '.join(w) in ' '.join(norm(' '.join(pp[lj:lj+2]))) and w[0] in norm(pp[lj]): found.append((pi,lj+1))
        print('MISMATCH',m.group(0),'|',q[:50],'| found',found); bad+=1
print(n,'citations',bad,'problems')
