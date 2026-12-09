def gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return a
def lcm(a,b):
    return (a//gcd(a,b))*b
print(lcm(12,18))
print(gcd(12,18))
def tt(a,b,hm):
    steps=lcm(a,b)
    ttt=[]
    for i in range(1,hm+1):
        ttt.append(i*steps)
    return ttt
for a,b in [(12,18),(10,15),(7,5),(20,80)]:
    print(f"Every {a} and every {b} minutes: together again after {lcm(a,b)} minutes;"f" next 4 times: {tt(a,b,4)}")
print()
try:
    text=input("Type 2 bus gaps in minutes, like 12 18 (or press Enter to finish): ")
except EOFError:
    text=""
parts=text.split()
if not parts:
    print("No gaps typed. Demo Only.")
elif len(parts)!=2 or not all(p.isdecimal() and len(p)<=6 and int(p)>0 for p in parts):
    print("Please type two whole numbers of minutes, each from 1 to 999999.")
else:
    a,b=int(parts[0]),int(parts[1])
    print(f"Every {a} and every {b} minutes: together again after {lcm(a,b)} minutes.")
print("Time: O(log min(a,b)) for gcd and lcm. Extra space: O(1).")