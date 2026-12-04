VAL={"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
def rti(text):
    text=text.strip().upper()
    if text=="":
        return None,0
    for letter in text:
        if letter not in VAL:
            return None,0
    total,steps=0,0
    for i in range(len(text)):
        vals=VAL[text[i]]
        if i+1<len(text) and vals<VAL[text[i+1]]:
            total=total-vals
        else:
            total=total+vals
        steps=steps+1
    return total,steps
def show(text):
    vals,steps=rti(text)
    if vals is None:
        print(f"  '{text}' is not a Roman numeral (use only I V X L C D M).")
    else:
        print(f"{text:>10}={vals:<5} | STEPS={steps}.")
for numeral in ["III","IX","LVIII","LXXVII","MCMXCIV","xiv"]:
    show(numeral)
print()
try:
    typed=input("Type a roman numeral (or press enter to finish): ").strip()
except EOFError:
    typed=""
if typed=="":
    print("No input has been entered.")
else:
    show(typed)