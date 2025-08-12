input=input("Enter the string :")
def is_palindrome(string):
    cleaned_str=string.replace(" ","").lower()
    reversed_str=cleaned_str[::-1]
    if cleaned_str==reversed_str:
        return True
    else:
        return False

if is_palindrome(input):
    print("The given string is a palindrome")
else:
    print("The given string is not a palindrome")
