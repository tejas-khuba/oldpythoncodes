def DivExp(a,b):
    assert a>0,"a should be greater than 0"
    assert b!=0,"b should not be zero"
    c=a/b
    return c

a=int(input())
b=int(input())
try:
    print(DivExp(a,b))
except AssertionError as err:
    print("Error:",str(err))
except AssertionError as err:
    print("Error2:",str(err))