num=int(input("enter a number"))
temp=num
sum=0
while num>0:
    digit=num%10
    sum=sum+digit**3
    num=num//10
if temp==sum:
    print("armstrong number")
else:
    print("not armstrong number")