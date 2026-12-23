import re,sys,subprocess,functools
sys.path.insert(0,'output/tools')
import pdfplumber
from case_lines import page_paragraphs
pdf=pdfplumber.open('data/cases/A2_case_material_2026.pdf')
@functools.lru_cache(None)
def paras(p):
    x=page_paragraphs(pdf,p)
    return x[1:] if p==14 else x  # p. 14: the case heading is typed text, not a paragraph (all other headings are graphics)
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
# Names, numbers and pages are the printed headings of the class file (graphics, so absent from the text extract; no 8 or 28).
C={1: ('Maurizio', '2-4'), 2: ('Alison', '5-6'), 3: ('Garry', '7-8'), 4: ('Janice', '9-11'), 5: ('Andrew', '12'), 6: ('Gerard', '13'), 7: ('Tess', '14'), 9: ('Vincent', '15'), 10: ('Joshua', '16'), 11: ('Pawel', '17-22'), 12: ('Reece', '23'), 13: ('Larry', '24'), 14: ('Angel', '25-26'), 15: ('Jimmy', '27-32'), 16: ('Gina', '33'), 17: ('Robert', '34-35'), 18: ('Lia', '36-39'), 19: ('Nathaniel', '40-41'), 20: ('Carolyn', '42-47'), 21: ('Teddy', '48-50'), 22: ('Lori', '51-52'), 23: ('Jo', '53-55'), 24: ('David', '56-57'), 25: ('Johnny', '58'), 26: ('Julie', '59-60'), 27: ('Lolly', '61-67'), 29: ('Randy S', '68-69'), 30: ('Tammy', '70-72'), 31: ('Patricia', '73-77'), 32: ('Toni', '78-79'), 33: ('Richard', '80'), 34: ('Jared', '81-82'), 35: ('Hick', '83-84'), 36: ('Clive', '85'), 37: ('Lindsay', '86'), 38: ('Ingrid', '87'), 39: ('Paul', '88'), 40: ('Stuart', '89-90')}
N={n:pg for n,pg in C.values()}; N["Tracey May"]="73-77"
miss=0
for m in re.finditer(r'\[(\d+), (\d+), (\d+)\]',t):
    pg=int(m.group(1)); hits=re.findall(r'\b('+'|'.join(sorted(N,key=len,reverse=True))+r')\b',t[:m.start()])
    c=hits[-1] if hits else None
    a,_,b=N.get(c,"0").partition('-'); b=b or a
    if not int(a)<=pg<=int(b): print('NARRATOR',m.group(0),'last narrator named:',c); miss+=1
    else: print('ok',c,m.group(0))
print(miss,'narrator problems')
