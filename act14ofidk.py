def gcdb(first,sec):
    steps=0
    for candidate in range(min(first,sec),0,-1):
        steps=steps+1
        if first%candidate==0 and sec%candidate==0:
            return candidate,steps
    return max(first,sec),steps
def gcde(first,sec):
    steps=0
    while sec!=0:
        first,sec=sec,first%sec
        steps=steps+1
    return first,steps
def compare(first,sec):
    g,ets=gcde(first,sec)
    gb,bs=gcdb(first,sec)
    print(f"gdc({first},{sec})={g}  Euclid steps: {ets}  brute force steps: {bs}")
for first,sec in [(16,24),(24,16),(12,8),(1071,462),(0,5),(832040,514229)]:
    compare(first,sec)
print()
try:
    text=input("Type 2 whole nums with a space between (or just press enter to finish): ")
except EOFError:
    text=""
parts=text.split()
if not parts:
    print("No nums typed: demo only")
else:
    try:
        first,sec=int(parts[0]),int(parts[1])
        if len(parts)!=2 or first<0 or sec<0 or first==sec==0:
            print("Please type exactly 2 whole numbers,0 or more, not both 0.")
        else:
            compare(first,sec)
    except (ValueError,IndexError):
        print("Please type exactly 2 whole numbers,0 or more not both 0.")