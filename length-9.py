s1=input("Enter string1:")
s2=input("Enter string2:")
c=" "
if(len(s1)==len(s2)):
    print("yes,Both strings of same length")
for i in range(len(s2)):
    c=c+s1[i]+s2[i];
else:
    print("Both are not same lengths");
print(c);
    
