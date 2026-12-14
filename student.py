
class Student:
    def __init__(self, name, department, marks):
        self.name = name
        self.department = department
        self.__marks = marks

    def calculate_total(self):
        return sum(self.__marks)

    def calculate_average(self):
        return self.calculate_total() / len(self.__marks)

    def display_details(self):
        print("Student Name:", self.name)
        print("Department:", self.department)
        print("Total Marks:", self.calculate_total())
        print("Average Marks:", self.calculate_average())


class TopperStudent(Student):
    def display_details(self):
        print("\nTOPPER STUDENT DETAILS")
        super().display_details()
        print("Congratulations! This student is a topper.")
