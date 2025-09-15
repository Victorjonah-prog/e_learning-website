# e learning website
from enum import Enum


class UserRole(Enum):
    STUDENT = "Student"
    INSTRUCTOR = "Instructor"


class User:
    def __init__(self, name, email, role: UserRole):
        self.name = name
        self.email = email
        self.role = role

    def get_info(self):
        return f"Name: {self.name}, Email: {self.email}, Role: {self.role.value}"


class Student(User):
    def __init__(self, name, email):
        super().__init__(name, email, UserRole.STUDENT)
        self.enrolled_courses = []

    def enroll_course(self, course):
        if self.role != UserRole.STUDENT:
            return f"{self.name} is not a student"
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)
            course.add_student(self)
            return f"{self.name} enrolled in {course.title}"
        return f"{self.name} is already enrolled in {course.title}"

    def view_courses(self):
        if not self.enrolled_courses:
            return f"{self.name} is not enrolled in any courses"
        return f"{self.name}'s Courses: {[course.title for course in self.enrolled_courses]}"


class Instructor(User):
    def __init__(self, name, email):
        super().__init__(name, email, UserRole.INSTRUCTOR)
        self.created_courses = []

    def create_course(self, title, content):
        if self.role != UserRole.INSTRUCTOR:
            return f"{self.name} is not an instructor"
        course = Course(title, content, self)
        self.created_courses.append(course)
        return course

    def view_created_courses(self):
        if not self.created_courses:
            return f"{self.name} has not created any courses"
        return f"{self.name}'s Courses: {[course.title for course in self.created_courses]}"


class Course:
    def __init__(self, title, content, instructor):
        self.title = title
        self.content = content
        self.instructor = instructor
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)
            return f"{student.name} added to {self.title}"
        return f"{student.name} is already in {self.title}"

    def view_students(self):
        if not self.students:
            return f"No students enrolled in {self.title}"
        return f"Students in {self.title}: {[student.name for student in self.students]}"



    
student1 = Student("Alice", "alice@example.com")
student2 = Student("Bob", "bob@example.com")
instructor = Instructor("Dr. Smith", "smith@example.com")

    
print(student1.get_info())  
print(instructor.get_info())  


course1 = instructor.create_course("Python Programming", "Learn Python basics")
course2 = instructor.create_course("Data Science", "Intro to data analysis")


print(student1.enroll_course(course1))
print(student2.enroll_course(course1))  
print(student1.enroll_course(course2))  

print(student1.view_courses())
print(instructor.view_created_courses())  
print(course1.view_students())  