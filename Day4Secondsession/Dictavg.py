students = {"Rahul": 85, "Priya": 92, "Amit": 78, "Sneha": 95, "Karan": 88}
summ=0
l=len(students)
for i in students.values():
    summ+=i
    avg=summ/l
print(avg)