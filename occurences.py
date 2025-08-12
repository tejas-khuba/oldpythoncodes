string="Tejas M Khuba is the greatest person on Earth"
count={}
for char in string:
    count.setdefault(char,0)
    count[char]+=1

print(count)
