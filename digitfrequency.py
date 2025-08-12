# num=(input("Enter the number"))
# num_list=list(num)
# num_set=set(num)
# freq={}
# for elem in num_set:
#     freq[elem]=num_list.count(elem)

# print(freq)
num=input("Enter your number")
freq={}
uniqdig=set(num)
for elem in uniqdig:
    freq[elem]=num.count(elem)
for k,v in freq.items():
    print(f"{k} occurs {v} times")

