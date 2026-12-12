class Person:
    def __init__(self, first_name, middle_name, last_name, age, gender, dob, role):
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.dob = dob
        self.role = role
        self.status = True

class Student(Person):
    def __init__(self, first_name, middle_name, last_name, age, gender, dob,
                 role, student_id, grade, section):
        super().__init__(first_name, middle_name, last_name, age, gender, dob, role)
        self.student_id = student_id
        self.grade = grade
        self.section = section



class Staff(Person):
    def __init__(self, first_name, middle_name, last_name, age, gender, dob,
                 role):
        super().__init__(first_name, middle_name, last_name, age, gender, dob, role)


