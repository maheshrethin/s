# hierarchical super() function
class family:
    def __init__(self, name):
        self.name = name
class parent(family):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
class child(parent):
    def __init__(self, name, age, school):
        super().__init__(name, age)
        self.school = school
c = child("Alice", 10, "Greenwood Elementary")
print(c.name)   # Output: Alice
print(c.age)    # Output: 10
print(c.school) # Output: Greenwood Elementary

   
