##########
#### Question 01
##########

class Student:
    def __init__(self, name="Unknown", studentid=0):
        self.name = name
        self.studentid = studentid

    def display_details(self):
        print("Name:", self.name, ", ID:", self.studentid)

    def placeholder_method(self):
        pass


s1 = Student()
s1.display_details()

s2 = Student("Ferdous", 101)
s2.display_details()

s3 = Student("Rahman", 102)
s3.display_details()


##########
#### Question 02
##########

class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("I am", self.name, ", a person.")


class Student(Person):
    def __init__(self, name, studentid):
        Person.__init__(self, name)
        self.studentid = studentid

    def introduce(self):
        print("I am", self.name, ", a student with ID", self.studentid)


class Teacher(Person):
    def __init__(self, name, subject):
        Person.__init__(self, name)
        self.subject = subject

    def introduce(self):
        print("I am", self.name, ", a teacher of", self.subject)


class GradStudent(Student):
    def __init__(self, name, studentid, research_area):
        Student.__init__(self, name, studentid)
        self.research_area = research_area

    def introduce(self):
        print("I am", self.name, ", a grad student with ID", self.studentid, "researching", self.research_area)


p = Person("Rahim")
p.introduce()

s = Student("Karim", 201)
s.introduce()

t = Teacher("Solaiman", "Machine Learning")
t.introduce()

g = GradStudent("Badhon", 301, "Air Quality Prediction")
g.introduce()


##########
#### Question 03
##########

class SecureStudent:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks

    def set_name(self, name):
        self.__name = name

    def set_marks(self, marks):
        self.__marks = marks

    def calculate_grade(self, bonus=0):
        total = self.__marks + bonus
        if total >= 80:
            grade = "A+"
        elif total >= 70:
            grade = "A"
        elif total >= 60:
            grade = "B"
        else:
            grade = "C"
        print("Student:", self.__name, ", Total Marks:", total, ", Grade:", grade)


class SportsPerson:
    def __init__(self, sport):
        self.sport = sport

    def show_sport(self):
        print("Plays:", self.sport)


class ScholarAthlete(SecureStudent, SportsPerson):
    def __init__(self, name, marks, sport):
        SecureStudent.__init__(self, name, marks)
        SportsPerson.__init__(self, sport)

    def show_profile(self):
        print("Name:", self.get_name())
        print("Marks:", self.get_marks())
        self.show_sport()


stu = SecureStudent("Shamit", 75)
stu.calculate_grade()
stu.calculate_grade(10)

athlete = ScholarAthlete("Hamza", 82, "Football")
athlete.show_profile()
athlete.calculate_grade(5)
