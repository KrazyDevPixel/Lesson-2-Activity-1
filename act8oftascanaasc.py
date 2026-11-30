import sys
def c(num,depth,show):
    if show:
        print("  "*depth+"Counddown("+str(num)+")  depth",depth)
    if num<=0:
        return 1,depth
    calls,deepest=c(num-1,depth+1,show)
    return calls+1, deepest
def cl(num):
    steps=0
    while num>=0:
        steps=steps+1
        num=num-1
    return steps
start=int(input("Count down from which number? "))
print("Trace of countdown("+str(start)+"):")
calls,deepest=c(start,1,True)
print("calls=",calls,"  deepest depth =",deepest)
print()
print("    n | recursive calls | deepest depth | loop steps")
for n in [10,100,500]:
    calls,deepest=c(n,1,False)
    print(f"{n:>6} | {calls:>15} | {deepest:>13} | {cl(n):>10}")
print()
print("Python's limit on waiting calls here:",sys.getrecursionlimit())
try:
    calls,deepest=c(5000,1,False)
    print("countdown(5000) finished:",calls,"calls")
except RecursionError:
    print("Countdown(5000)-> RecursionError: the call stack is full")
print("countdown_loop(5000)->",cl(5000),"steps(a loop needs no stacks)")
