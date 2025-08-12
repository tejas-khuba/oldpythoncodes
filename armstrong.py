num=(input("Enter the number"))

l=len(num)
sum=0
for digit in num:
    sum+=(int(digit))**l

if sum==int(num):
    print("the number is an armstrong number")
else:
    print("the number is not an armstrong number")
    