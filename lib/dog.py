# Dog model goes here
class Dog:
 def __init__(self, name,breed,age,lastcheckup=None):
    self.name=name
    self.breed=breed
    self.age=age
    self.lastcheckup=lastcheckup

 def checkup(self,date):
   print(f"checking up with {self.name} on {date}")
   self.checkup=date

 def birthday_celebration(self):
   self.age += 1
   print(f"{self.name} is turning {self.age}")
Bosco=Dog(
  "Bosco",
  "African Bosco" ,
  2,
  "1/12/25")
Mutina =Dog(
  name ="Mutina",
  age=3,
  breed="Afican Bosco"
)
print(Bosco.breed)
Bosco.checkup("12/1/2026")
print(Bosco.checkup)
Mutina.birthday_celebration()
print(Mutina.age)