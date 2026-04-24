class Animals:
    def speak(self):
        print("Animals can speak")
        
class Dog(Animals):
    def speak(self):
        print("Dogs can bark")
        
D = Dog()
D.speak()