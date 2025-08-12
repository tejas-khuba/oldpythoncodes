# sentence=input("Enter the sentence: ")
# vowels_list=["a","e","i","o","u"]
# new_sentence=""
# for char in sentence:
#     if char.lower() in vowels_list:
#         pass
#     else:
#         new_sentence+=char

# print(new_sentence)

sentence=input("Enter your sentence: ")
vowels=list("aeiou")
new_sentence=""
for char in sentence:
    if char.lower() in vowels:
        pass
    else:
        new_sentence+=char
print(new_sentence)