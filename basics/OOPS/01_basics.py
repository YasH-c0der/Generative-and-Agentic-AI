class Chai:
    def __init__(self, type_):
        self.type = type_

    def describe(self):
        return f"This is a {self.type} chai"
    
masala_chai = Chai()

print(f"{masala_chai.describe()}")