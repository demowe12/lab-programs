num=int(input("Enter the length of the fibonacci series to be generated: "))
a=0
b=1
print(a,b,end=" ")
for i in range(2,num):
    c=a+b
    print(c,end=" ")
    a=b
    b=c