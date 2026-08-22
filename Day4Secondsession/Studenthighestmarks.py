students = {"Rahul": 85, "Priya": 92, "Amit": 78, "Sneha": 95, "Karan": 88}
maxx=0
for i in students.values():
    if maxx<i:
        maxx=i
for i in students.keys():
    if students[i]==maxx:
        print(i)
        break