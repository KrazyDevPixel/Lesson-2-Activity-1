def rn(n):
    rn=0
    steps=0
    while n>0:
        digit=n%10
        n=n//10
        rn=rn*10+digit
        steps=steps+1
    return rn,steps
def ip(n):
    if n<0:
        return False
    return rn(n)[0]==n
def rep(num):
    if num<0:
        print(f"{num} is not a palindrome: the minus sign cannot be read backwards")
        return
    rev,steps=rn(num)
    word="is"if ip(num) else "is not"
    print(f"{num} reversed is {rev} after {steps} digit step(s): {num} {word} a palindrome.")
for num in [121,12321,120,7,0,-121]:
    rep(num)
print()
try:
    text=input("Type a whole number to check (or just press enter to finish): ").strip()
except EOFError:
    text=""
if text=="":
    print("No number typed: demo only.")
else:
    try:
        rep(int(text))
    except ValueError:
        print(repr(text)," is not a whole number. Type digits only, for example 1331.")