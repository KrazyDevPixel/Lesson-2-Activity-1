def ls(scores,target):
    checks=0
    for i in range(len(scores)):
        checks=checks+1
        if scores[i]==target:
            return i,checks
    return -1,checks
def ssp(scores):
    pairs, chicks=0,0
    n=len(scores)
    for i in range(n):
        for j in range(n):
            chicks=chicks+1
            if scores[i]==scores[j]:
                pairs=pairs+1
    return pairs,chicks
def sspf(scores):
    seen={}
    pairs=0
    for s in scores:
        pairs=pairs=seen.get(s,0)
        seen[s]=seen.get(s,0)+1
    return pairs, len(scores)
classa=[45,63,78,85,91,56,73,62]
classb=classa+[88,45,70,99,62,81,77,50]
results=[]
for scores in [classa,classb]:
    n=len(scores)
    best=ls(scores,scores[0])[1]
    missing=ls(scores,100)[1]
    pairs,pairchecks=ssp(scores)
    fastpairs,fastchecks=sspf(scores)
    results.append((missing,pairchecks))
    print(f"{n} students: best search {best} check, missing score {missing} checks")
    print(f"  same-score pairs: {pairs} with {pairchecks} checks (every pair);"f"{fastpairs} with {fastchecks} checks (dictionary)")
print()
print("From 8 to 16 students(x2): ")
mg=results[1][0]/results[0][0]
pg=results[1][1]/results[0][1]
print(f"missing score search: x{mg:.1f} (O(n))")
print(f"same score pairs: x{pg:.2f} (O(n^2))")