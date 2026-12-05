from employee import Employee
from developer import Developer

emp1 = Employee(101,"john","john@gmail.com")
emp2 = Employee(102,"peter","peter@gmail.com")
emp3 = Employee(103,"alice","alice@gmail.com")

print(emp1.display_details())
print(emp2.display_details())
print(emp3.display_details())

#from developer import Developer

dev1 = Developer(104,"david","david@gmail.com","python")
print(dev1.display_details())

