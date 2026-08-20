students=list(map(str,input().split()))
students.append("Karan")
students.insert(2,"Sneha")
students.remove("Aman")
students.sort()
student1=students[::-1]
print(student1)