def cs(n):
    return 1
def ls(n):
    l,h,ch=0,n-1,0
    while l<=h:
        m=(l+h)//2
        ch=ch+1
        l=m+1
    return ch
def lis(n):
    checks=0
    for i in range(n):
        checks=checks+1
    return checks
def qs(n):
    checks=0
    for i in range(n):
        for j in range(n):
            checks=checks+1
    return checks
rungs=[("0(1)",cs),("O(log n)",ls),("O(n)",lis),("O(n^2)",qs)]
print("rung      steps at n=1000  steps at n=2000  n doubled: steps x")
for name, count in rungs:
    s1k=count(1000)
    s2k=count(2000)
    print(f"{name:>10} {s1k:>15,} {s2k:>17,} {(s2k/s1k if s1k else 0):>17.2f}")
print("(every number above was counted by running the loops!)")
print()
n=int(input("Big n to test(the demo uses 1000000): "))
print(f"At n=1,000,000: O(1)=",cs(n),"O(log n)=",ls(n),"  O(n) =",f"{lis(n):,}")
print("O(n^2) would be",f"{n*n:,}","steps too many to count here")