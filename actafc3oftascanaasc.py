def fs(seats,target):
    l,h,c=0,len(seats)-1,0
    while l<=h:
        m=(l+h)//2
        c=c+1
        if seats[m]==target:
            return m,c
        elif seats[m]<target:
            l=m+1
        else:
            h=m-1
    return -1,c
def fsr(seats,target,l,h,d):
    if l>h:
        return -1,d
    m=(l+h)//2
    if seats[m]==target:
        return m,d
    elif seats[m]<target:
        return fsr(seats,target,m+1,h,d+1)
    else:
        return fsr(seats,target,l,m-1,d+1)
    return -1,0
seats=[101,104,108,112,115,120,125,130,135,140,145,150]
print("Free seats:" ,seats)
for target in [130,101,150,133]:
    index,c=fs(seats,target)
    rindex,d=fsr(seats,target,0,len(seats)-1,0)
    if index==-1:
        print(f"Seat {target}: not free   loop checks ={c}  recursion depth={d}")
    else:
        print(f"Seat {target}:index {index}  loop checks ={c}  recursion depth={d}")
print(f"Same answers with {len(seats)} seats. Loop: O(log n) time, O(1) extra space.")
print("Recursion: O(log n) time, O(log n) extra space (one waiting call per halving).")
print("Empty coach:",fs([],120),fsr([],120,0,-1,1))