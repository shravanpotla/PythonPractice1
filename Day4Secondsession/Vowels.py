Str=input().lower()
Count=0
for vowel in range(len(Str)):
    if Str[vowel] in "aeiuo":
        Count+=1
print(Count)