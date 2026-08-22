Str=input()
reverse=Str[::-1]
if Str.lower()==reverse.lower():
    print("Palindrome")
else:
    print("Not Palindrome")