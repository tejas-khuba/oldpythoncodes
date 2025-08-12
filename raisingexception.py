def lineprint(sym,l):
    if len(sym)!=1:
        raise Exception("Symbol must be a single character string")
    if l<=2:
        raise Exception("length must be greater than 2")
    print(sym*l)

for sym,l in (("*",4),("9",1),("/",9)):
    try:
        lineprint(sym,l)
    except Exception as err:
        print("An exception occured:",str(err))

