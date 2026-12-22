"""#string and mapping
l=[1,2,2,3,4,5]
l= list(map(int,input().split(",")))
print(l)


#ascii value
a = 65
b="a"
print(chr(a))
print(ord(b))"""

#gett the string from the user, print the number of vowle

s = input("enter string :")
count=0
for i in s:
    if i in "aeiouAEIOU": #[a,e,i,o,u,A,E,I,O,U]
       count += 1
print(count)