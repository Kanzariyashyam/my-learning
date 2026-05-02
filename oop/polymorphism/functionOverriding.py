class Employee:
    def get_disignation(self):
        print("Disignation=Employee")

class Teachar(Employee):
    def get_disignation(self):
        print("disignation=teachar")



t1=Teachar()
t1.get_disignation()