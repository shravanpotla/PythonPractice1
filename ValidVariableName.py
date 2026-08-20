def ValidName(VariableName):
    if VariableName[0].isalpha() or VariableName[0]=="_":
        return True
    else:
        return False
StringVariable=input()
print(ValidName(StringVariable))