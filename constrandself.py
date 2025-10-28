class computer:
    
    def __init__(self):
        self.name = "Dharnesh"
        self.age = 25

    #def update(self):
     #   self.age = 34

    def compare(self,c2):
       if self.age == c2.age:
           return True
       else:
           return False

c1 = computer()
c2 = computer()

if c1.compare(c2):
    print("They are same")
else:
    print("Ther are different")

#c1.update()

print(c1.name)
print(c2.name)