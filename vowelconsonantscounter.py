import string
sentence=input("Enter the sentence: ")
vowel_list=list("aeiou")
consonant_list=list(ch for ch in string.ascii_lowercase if ch not in vowel_list)
# print(vowel_list)
# print(consonant_list)
vowel_count=0
consonant_count=0
for char in sentence.lower():
    if char in vowel_list:
        vowel_count+=1
    elif char in consonant_list:
        consonant_count+=1

print("Number of vowels:", vowel_count)
print("Number of consonants:",consonant_count) 

