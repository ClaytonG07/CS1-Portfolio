#GPACalculator.py
""""""
class Course:
    
    def __init__(self, name, credit, grade):
        self.name = name
        self.credit = credit
        self.grade = grade

    @property
    def name(self):
        return self._name
    @property
    def credit(self):
        return self._credit
    @property
    def grade(self):
        return self._grade

    @name.setter
    def name(self, name):
        name = name.upper()
        self._name = name
    @credit.setter
    def credit(self, credit):
        if credit <= 0:
            raise ValueError("Credits must be a positive integer")
        self._credit = credit
    @grade.setter
    def grade(self, grade):
        grade = grade.upper()
        if grade != "A":
            if grade != "B":
                if grade != "C":
                    if grade != "D":
                        if grade != "F":
                            raise ValueError("Grade must be A, B, C, D, or F")
        self._grade = grade


    def __repr__(self):
        return f"{self.name}, {self.grade}, {self.credit} credits"

    def getPoints(self):
        points = 0
        if self._grade == "A":
            points = self._credit * 4
        elif self._grade == "B":
            points = self._credit * 3
        elif self._grade == "C":
            points = self._credit * 2
        elif self._grade == "D":
            points = self._credit * 1
        elif self._grade == "F":
            points = self._credit * 0
        return points

def calculateGPA(course_list):
    total_points = 0
    total_credits = 0
    for course in course_list:
        total_points += course.getPoints()
        total_credits += course.credit
    GPA = total_points/total_credits
    return GPA
    

course_count = int(input("How many course did you take?"))
if course_count < 1: #course_cound validation
    raise ValueError("Course count must be a positive integer")

course_objects = []
for i in range(course_count): #course information
    course_name = input(f"Course {i+1} name: ")
    course_grade = input(f"Course {i+1} grade: ")
    course_credits = int(input("Number of credits: "))
    temp = Course(course_name, course_credits, course_grade)
    course_objects += [temp]
    print(temp)

grade_list = []
for course in course_objects:
    grade_list += [course.grade]
grade_list.sort()

for grade in grade_list:
    print(grade)

final_GPA = calculateGPA(course_objects)
print(f"Your GPA is: {final_GPA:.3f}")    