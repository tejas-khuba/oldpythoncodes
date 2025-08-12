def digit_powersum(num,l):
    if num==0:
        return 0
    else:
        return digit_powersum(num//10,l)+(num%10)**l

num=int(input("Enter the number :"))
l=len(str(num))
if digit_powersum(num,l)==num:
    print("The number is an armstrong number")
else:
    print("the number is not an armstrong number")

