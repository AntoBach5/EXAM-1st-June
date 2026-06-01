#Dictionary:
class_grades = {
    "alphonso": 60, 
    "antonio": 72, 
    "mateo": 85,
    "juana": 99, 
    "lola": 47
}

#Sum and average
length_of_class = len(class_grades)
average_in_class = sum(class_grades.values()) / length_of_class
print(f"The average grade is: {average_in_class}")

#Grades, max and min
best_grade = max(class_grades.values())
worst_grade = min(class_grades.values())

print(f"The best grade was: {best_grade} & the worst grade was: {worst_grade}")

#search for a specific student
search_entered = input("Enter any name from whom you want to find the grade: ").lower()

print(f"{search_entered}'s grade is:", class_grades.get(search_entered, "That name is not in the system."))