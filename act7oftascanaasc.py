def ls(items,target):
    checks=0
    for i in range(len(items)):
        checks=checks+1
        if items[i]==target:
            return i,checks
    return -1,checks
def r(checks,l,m,h,v):
    print(f"checks: {checks}: low: {l} mid: {m} high: {h} value: {v}.")
def bs(items,target,show=False):
    low=0
    high=len(items)-1
    checks=0
    while low<=high:
        mid=(low+high)//2
        checks=checks+1
        if show:
            r(checks,low,mid,high,items[mid])
        if items[mid]==target:
            return mid,checks
        elif items[mid]<target:
            low=mid+1
        else:
            high=mid-1
    return -1,checks
sc=[1,3,5,7,9,11,13,15,17]
print("Sorted list: ",sc,"  n =",len(sc))
pr=int(input("Search for a number that is in the list: "))
ab=int(input("Searchf or a number that is not in the list: "))
for target in[pr,ab]:
    print()
    print("Binary search for ",target)
    index,checks=bs(sc,target,True)
    if index==-1:
        print(f"Result: {target} is not in the list ({checks} checks)")
    else:
        print(f"Result: {target} found at index {index} ({checks} checks)")
print()
print("target | linear checks | binary checks")
for target in [1,9,17,4]:
    print(f"{target:>6} | {ls(sc,target)[1]:>13} | {bs(sc,target)[1]:>13}")
print()
print("Worst case: search for a number bigger than every item")
for n in [9,100,1000,1000000]:
    items=list(range(n))
    checks=bs(items,n)[1]
    print(f"  n = {n:>9,}  binary search checks = {checks}")
