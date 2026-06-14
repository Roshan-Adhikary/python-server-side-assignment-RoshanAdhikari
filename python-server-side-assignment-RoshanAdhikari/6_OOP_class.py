# 6. Develop a simple OOP-based Python class Student with attributes like name, roll
# number, and marks. Implement methods to input and display details.


class Student:  #Using "Student" as class name
   
    def input_details(self):    #method/Functiom to input student details
        self.name = input("Name : ")
        self.roll_number = int(input("Roll number : "))
        self.marks = float(input("Marks : "))

    def display_details(self): #method/Function to display student details
        print("\n Student details :")
        print("Name = ", self.name)
        print("Roll number = ", self.roll_number)
        print("Marks = ", self.marks)


Students =  Student()
Students.input_details()
Students.display_details()