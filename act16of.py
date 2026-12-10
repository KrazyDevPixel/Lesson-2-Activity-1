
def sieve(n):
    ip=[True]*(n+1)
    ip[0]=False
    ip[1]=False
    crossings=0
    prime=2
    while prime*prime<=n:
        if ip[prime]:
            for multiple in range(prime*prime,n+1,prime):
                if ip[multiple]:
                    ip[multiple]=False
                    crossings=crossings+1
        prime=prime+1
    primes=[]
    for k in range(2,n+1):
        if ip[k]:
            primes.append(k)
    return primes,crossings
def rn(n):
    rev,steps=0,0
    while n>0:
        rev=rev*10+n%10
        n=n//10
        steps=steps+1
    return rev,steps
print("Primes up to 30:",sieve(30)[0])
print()
print("        n   primes   crossings   crossings per number")
for n in [10**4,10**5,10**6]:
    primes,crossings=sieve(n)
    print(f"{n:>9} {len(primes):>8} {crossings:>11} {crossings/n:>22.3f}")
print()
limit=3000
text=input("Find the palindromic primes up to (type 3000): ").strip()
if text.isdecimal() and len(text)<=6 and int(text)>=2:
    limit=int(text)
primes,crossings=sieve(limit)
palindromes=[]
digit_steps=0
for prime in primes:
    rev,dslol=rn(prime)
    digit_steps=digit_steps+dslol
    if rev==prime:
        palindromes.append(prime)
print("Palindromic primes up to",limit,":",palindromes)
print("How many:",len(palindromes)," Steps (crossings+digit steps):",crossings+digit_steps)
print("Brute force would divide every number by 1..num:",limit*(limit+1)//2,"divisions")