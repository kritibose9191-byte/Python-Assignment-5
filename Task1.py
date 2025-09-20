student={"Alice": 85,"Bob": 77, "Daniel": 80}
name = input("Enter student's name: ").title()
if name in student:
	print(f"{name}'s marks: {student[name]}")
else: 
	print("Student not found")