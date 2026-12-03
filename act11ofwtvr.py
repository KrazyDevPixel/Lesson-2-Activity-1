def rwn(pr):
    try:
        text=input(pr).strip()
    except EOFError:
        return None
    if text=="":
        return None
    if not text.isdecimal() or len(text)>13 or int(text)>10**12:
        print("Please type a whole number from 0 to 10000000000000, for example 36")
        return None
    return int(text)
def factbruce(n):
    found,checks=[],0
    for i in range(1,n+1):
        checks=checks+1
        if n%1==0:
            found.append(i)
    return found,checks
def factpairs(n):
    small,large=[],[]
    checks=0
    i=1
    while i*i<=n:
        checks=checks+1
        if n%i==0:
            small.append(i)
            if i!=n//i:
                large.append(n//i)
        i=i+1
    large.reverse()
    return small+large,checks
for n in [36,97,100]:
    found,checks=factpairs(n)
    print(f"{n} has {len(found)} factors: {found}")
    print(f"   checks:pairs {checks}  brute force {factbruce(n)[1]}")
print()
big=1000000
print(f"n={big}: pairs {factpairs(big)[1]} checks, brute force {factbruce(big)[1]} checks")
print()
n=rwn("Type a whole number 1 or more (or press Enter to finish):")
if n is None:
    print("No number checked")
elif n==0:
    print("0 has no list of factors: every number divides 0. Type 1 or more.")
else:
    found,checks=factpairs(n)
    print(f"{n} has {len(found)} factors: {found}  checks:{checks}")