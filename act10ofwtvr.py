def rwn(pr):
    try:
        text=input(pr).strip()
    except EOFError:
        return None
    if text=="":
        return None
    if not text.isdecimal() or len(text)>1000:
        print("Please type a whole number like 153(digits only, at most 1000 of them).")
        return None
    return int(text)
def isarm(n):
    d=len(str(n))
    total,steps=0,0
    temp=n
    while temp>0:
        digit=temp%10
        total=total+digit**d
        temp=temp//10
        steps=steps+1
    return total==n,steps
for n in [0,1,9,10,153,154,370,371,407,9474]:
    ok,steps=isarm(n)
    if ok:
        print(f"{n:>5} is an Armstrong number     digit steps = {steps}")
    else:
        print(f"{n:>5} is not an Armstrong number  digit steps = {steps}")
print()
n=rwn("Type a whole number to check( or press entrer to finish):")
if n is None:
    print("No number checked")
else:
    ok,steps=isarm(n)
    print(n, "is an armstrong number:",ok,f"  digit steps = {steps}")