sc=13
ak=9
def bits(number,width=4):
    return format(number&((1<<width)-1),f"0{width}b")
print("MY SECRET CODE BIT SCANNER")
print(f"Secret code: {sc} Binary: {bits(sc)}")
print(f"Access key: {ak} Binary:{bits(ak)}")
print("PART 1: Bits and Binary")
print("Binary numbers only use 0 and 1.")
print("Secret code binary:",bits(sc))
print("Access key binary:",bits(ak))
ar=sc&ak
oort=sc|ak
print("PART 2: AND & OR")
print("AND RESULT:",ar,"BINARY:",bits(ar))
print("OR RESULT:",oort,"BINARY:",bits(oort))
print("AND KEEPS ONLY POSITIONS WHERE BOTH BITS ARE 1.")
print("OR KEEPS POSITIONS WHERE ATLEAST 1 BIT IS 1.")
nr=(~sc)&0b1111
xr=sc^ak
print("PART 3:NOT AND XOR")
print("NOT secret code within 4 bits:",nr,"Binary:",bits(nr))
print("XOR Result:",xr,"Binary:",bits(xr))
print("XOR gives 1 when the compared bits are different.")
ls=sc<<1
rs=sc>>1
print("PART 4: Left and Right shift")
print(f"Left shift results: {ls}, Binary: {bits(ls,5)}")
print(f"Right shift results: {rs}, Binary: {bits(rs)}")
print("Left shift moves bits left. Right shift moves bits right.")
xc=sc^1
print("PART 5: Odd or even with XOR")
print("Secret code XOR 1:",xc)
if xc==sc-1:
    print("Secret code is Odd because XOR with 1 reduced it by 1.")
else:
    print("Secret code is Even because XOR with 1 increased it by 1")
bit_count=sc.bit_count()
print("PART 6: Counting bits")
print("Number of 1 bits in Secret Code:",bit_count)
print("SUMMARY")
print(f"Secret code: {sc} Binary: {bits(sc)}")
print(f"Access key: {ak} Binary:{bits(ak)}")
print("AND:",ar)
print("OR:",oort)
print("NOT within 4 bits:",nr)
print("XOR:",xr)
print("LEFT SHIFT:",ls)
print("RIGHT SHIFT:",rs)
print("1 Bits Count:",bit_count)