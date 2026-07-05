print("Your pocket CGPA calculator")
total_gradepoints = 0
total_units = 0
num_of_courses = int(input("How many courses do you offer? : "))
for i in range(num_of_courses):
  print("Course", i + 1) 
  unit = int(input("Enter course unit: "))
  grade = input("Enter your grade in the course(A,B,C,D,E,F): ").upper()
  if grade == "A":
    point = 5
  elif grade == "B":
    point = 4
  elif grade == "C":
    point = 3
  elif grade == "D":
    point = 2
  elif grade == "E":
    point = 1
  elif grade == "F":
    point = 0
  else:
    print("Input a valid grade")
  total_units += unit 
  total_gradepoints += point * unit
cgpa = total_gradepoints / total_units
print("Your CGPA iS: ", round(cgpa,2))