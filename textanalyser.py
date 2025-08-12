def analysetext(sentence):
    word_count=len(sentence.split())
    # for i in range(word_count):
    #     print(i+1,":", sentence.split()[i])
    print("The number of words in the sentence is ",word_count)
    digit_count=sum(1 for char in sentence if char.isdigit())
    print("Number of digits:",digit_count)
    uppercase_count=sum(1 for char in sentence if char.isupper())
    print("Number of uppercase letter:",uppercase_count)
    lowercase_count=sum(1 for char in sentence if char.islower())
    print("Number of lowercase letters:",lowercase_count)
sentence=input("Enter your sentence: ")
analysetext(sentence)