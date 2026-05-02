'''class Employee:
    emp_time="9am to 5pm"
    emp_ceo="Shyam"


class worker(Employee):
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary



class ceo(Employee):
    def __init__(self,time):
        self.time=time



c1=ceo("4pm")
print(c1.time)
print(c1.emp_time,c1.emp_ceo)



w1=worker("vishal",500000)
print(w1.name,w1.salary)'''







class Employee:
    __ceo_name="shyam"
    age=19


class info(Employee):
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary



f=info("rahul",123)
#print(f.name,f.salary)

print(f._Employee__ceo_name)
