# Parent class/ Super class
class Bird:
    def __init__(self):
        print("Bird is ready")

    def whoisThis(self):
        print("I am Bird")

    def swim(self):
        print("I Swim faster")

# Child class/ Sub class
class Penguin(Bird):
    def __init__(self):
        super().__init__()
        print("Penguin is ready")

    def whoisThis(self):
        print("I am Penguin")

    def run(self):
        print("I run faster")            

obj = Penguin()
obj.whoisThis()
obj.swim()
obj.run()      
Bird.whoisThis(obj)  
