class Employee:
    def __init__(self, empno, empname, deptname, salary):
        self.empno = empno
        self.empname = empname
        self.deptname = deptname
        self.salary = salary

    def display(self):
        print(f"Employee No   : {self.empno}")
        print(f"Employee Name : {self.empname}")
        print(f"Department    : {self.deptname}")
        print(f"Salary        : {self.salary}")
        print("-" * 30)

    def __del__(self):
        print(f"Destructor called: Cleaning up Employee '{self.empname}' (ID: {self.empno})")

emp1 = Employee(101, "Saket", "Engineering", 65000.0)
emp2 = Employee(102, "Shivam", "Data Science", 72000.0)

emp1.display()
emp2.display()

del emp1
del emp2