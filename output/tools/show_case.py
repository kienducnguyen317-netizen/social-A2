"""Print one or more cases paragraph by paragraph with line numbers. Usage (from repo root): python3 output/tools/show_case.py 7 12"""
import sys, subprocess
R={1:"2-4",2:"5-6",3:"7-8",4:"9-11",5:"12",6:"13",7:"14",8:"15",9:"16",10:"17-22",11:"23",12:"24",13:"25-26",14:"27-29",15:"30-32",16:"33",17:"34-35",18:"36-39",19:"40-41",20:"42-47",21:"48-50",22:"51",23:"52",24:"53-55",25:"56-57",26:"58",27:"59-60",28:"61-67",29:"68-69",30:"70-72",31:"73-77",32:"78-79",33:"80",34:"81-82",35:"83-84",36:"85",37:"86",38:"87",39:"88",40:"89-90"}
for c in map(int, sys.argv[1:]):
    a,_,b=R[c].partition('-'); b=b or a
    out=subprocess.run(['python3','-I','output/tools/case_lines.py',a,b],capture_output=True,text=True).stdout
    print(f"##### CASE {c}")
    cur=None;buf=[]
    for line in out.splitlines():
        k,t=line.split(' | ',1); p,P,L=k.split()
        if p+P!=cur:
            if buf: print(cur_lab,'|',' '.join(buf))
            cur=p+P;cur_lab=f"{p[1:]},{P[1:]}";buf=[]
        buf.append(f"[{L[1:]}]{t.strip()}")
    if buf: print(cur_lab,'|',' '.join(buf))
