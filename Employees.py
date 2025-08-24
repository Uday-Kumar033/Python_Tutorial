class Employees:   #Class
    Company = 'Quantum_University'
    #Contructor
    def __init__(self, Name, Email, Dept, Salary):
        self.Name = Name
        self.Email = Email
        self.Dept = Dept
        self.Salary = Salary
#Method
    def emp_info(self):
        print(f'Name is {self.Name}')
        print(f'Email is {self.Email}')
        print(f'Department is {self.Dept}')
        print(f'Salary is {self.Salary}')
        print()
            
    def change_dept(self, new_dept):
        self.Dept= new_dept
        print(f"Department changed to {new_dept}")

# print(Employees.Company)
# #Object creation
# emp1 = Employees('Raju', 'email@gmail.com', 'Btech', 2000) #Object
# emp2 = Employees('Uday', 'uday@gmail.com', 'Btech', 2100) #Object

# emp1.emp_info()
# emp2.emp_info()
# emp1.change_dept('Bca')
# emp1.emp_info()