def reverseWords(s):
    s=s.split()
    out=[]
    for i in range(len(s)):
        out.append(s.pop())
    return "".join(out)

s=input("Enter the String:")
print(reverseWords(s))
        