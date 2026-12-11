class Student:
    def __init__(self):
        self.__name =""
        self.__roll_num= 0
        self.__marks= 0

    def set_name(self, name):
        if name.strip()==" ":
         print("Name cannot be empty")
        else:
           self.__name=name

    def set_roll_num(self, roll_num):
            if roll_num < 0 or roll_num >100:
               print("Roll num must be between 1 to 100")
            else:
              self.__roll_num = roll_num

    def set_marks(self, marks):
            if marks < 0 :
               print(" marks cannot be negative")
            else:
             self.__marks=marks

    def get_name(self):
        return self.__name

    def get_roll_num(self):
        return self.__roll_num
    
    def get_marks(self):
        return self.__marks

    



s1=Student()
s1.set_name("Rahul")
s1.set_roll_num(-1)
s1.set_marks(-22)
print(s1.get_name())
print(s1.get_roll_num())
print(s1.get_marks())