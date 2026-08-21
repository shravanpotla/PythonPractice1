students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78,
    "Sneha": 95,
    "Karan": 88
}
Highest=0
for marks in students.values():
    if Highest<marks:
        Highest=marks
print(Highest)
