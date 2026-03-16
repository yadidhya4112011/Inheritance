# Parent class
class person:
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

class employee(person):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post
        person.__init__(self, name, idnumber)  

    def display(self):
        print("Name:",self.name, "ID Number:",self.idnumber, "Salary:",self.salary, "Post:",self.post)            


obj = employee("John", 12345, "50k", "Manager")
obj.display()        