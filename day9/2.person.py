class person:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

    def display_person(self):
        print("name:",self.name)
        print("age:",self.age)
        print("gender:",self.gender)

class student(person):
    def __init__(self,name,age,gender,student_id,course,college_name):
        super().__init__(name,age,gender)

        self.student_id=student_id
        self.course=course
        self.college_name=college_name

    def display_student(self):
        print("student id:",self.student_id)
        print("course:",self.course)
        print("college:",self.college_name)

obj=student("pranathi",21,"female",101,"cse-ds","mrce")
obj.display_person()
obj.display_student()