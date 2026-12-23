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
for m in re.finditer(r'\[((?:[A-Z][^\[\],]*?, )?)(\d+), (\d+), (\d+)\]',t):
    n+=1
    name=m.group(1);p,pa,li=map(int,m.groups()[1:])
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

# Format since v13: [page, paragraph, line], so the narrator must be named in the text just before the quote,
# and the page must belong to that narrator's case.
R={1:"2-4",2:"5-6",3:"7-8",4:"9-11",5:"12",6:"13",7:"14",8:"15",9:"16",10:"17-22",11:"23",12:"24",13:"25-26",14:"27-29",15:"30-32",16:"33",17:"34-35",18:"36-39",19:"40-41",20:"42-47",21:"48-50",22:"51",23:"52",24:"53-55",25:"56-57",26:"58",27:"59-60",28:"61-67",29:"68-69",30:"70-72",31:"73-77",32:"78-79",33:"80",34:"81-82",35:"83-84",36:"85",37:"86",38:"87",39:"88",40:"89-90"}
N={"Janice Jordan":4,"Tess":7,"Vinny":8,"Paweł":10,"Johnny Cook":26,"Tammy Lambert":30,"Tracey May":31,"Richard":33,"Ingrid":38,"Paul":39,"Stuart":40}
miss=0
for m in re.finditer(r'\[(\d+), (\d+), (\d+)\]',t):
    pg=int(m.group(1)); before=t[:m.start()]
    hits=[(x.start(),N.get(x.group(0)) or int(x.group(1))) for x in re.finditer(r'Case (\d+)|'+'|'.join(N),before)]
    c=hits[-1][1] if hits else None
    a,_,b=R.get(c,"0").partition('-'); b=b or a
    if not int(a)<=pg<=int(b): print('NARRATOR',m.group(0),'last named case',c); miss+=1
print(miss,'narrator problems')
