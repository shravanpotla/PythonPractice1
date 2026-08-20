Sen=input()
Sen=Sen.split()
var=Sen[0]
for i in range(1,len(Sen)):
    if var.upper() > Sen[i].upper():
        var=Sen[i]
print(var)