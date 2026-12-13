def s(n):
    ip=[True]*(n+1)
    ip[0]=False
    ip[1]=False
    c=0
    p=2
    while p*p<=n:
        if ip[p]:
            for i in range(p*p,n+1,p):
                if ip[i]:
                    ip[i]=False
                    c+=1
        p=p+1
    pr=[]
    for k in range(2,n+1):
        if ip[k]:
            pr.append(k)
    return pr,c
ap,cr=s(99)
cds=[]
for pr in ap:
    if pr>=10:
        cds.append(pr)
print(f"Team codes (two-digit primes):{cds}")
print(f"How many codes:{len(cds)}")
if len(cds)>0:
    print(f"Smallest:{cds[0]} \nLargest:{cds[-1]}")
print(f"Crossings made by the sieve up to 99:{cr}")
print("Time:O(n log log n) for the sieve. Space: O(n) for the True/False list.")