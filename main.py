# Write a program to create a class with name Student and perform the following tasks - Create a class variable grade and name Create a function to print a sentence Create a function to print class variables grade and name Create an object of class Student Call the two functions to execute them

class student:
    grade = 10
    name = "Pingu"

    def sentence (self):
        print("Hello, I am a Student.")
    
    def variables (self):
        print("My name is ", self.name)
        print("I study in Grade ", self.grade)

obj = student()
obj.sentence()
obj.variables()