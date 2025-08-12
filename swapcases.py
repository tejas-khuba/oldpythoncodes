def swapcases(string):
    for char in string:
        if char.isupper():
            print(char.lower(),end="")
        elif char.islower():
            print(char.upper(),end="")

swapcases("Java")