class Techar:
    name="vishal sir"
    subject="Python"


class student(Techar):
    def __init__(self,salary,years):
        self.salary=salary
        self.years=years


s1=student(7000,5)
print(s1.name,s1.salary,s1.years,s1.subject)