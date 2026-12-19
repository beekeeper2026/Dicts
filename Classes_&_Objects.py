class Student():
    def __init__(self, id, name, fav_color): 
        self.id=id
        self.name=name
        self.age=11
        self.fav_color=fav_color
        self.teacher="Mrs Brown"
        print("hi")
    def show_details(self):
        print(self.id, self.name, self.age, self.fav_color, self.teacher)
    def update_age(self):
        x=input("How old are you? ")
        self.age=x


student_1=Student(1, "Berat", "Black")
student_1.show_details()
student_2=Student(2, "Bob", "Red")
student_2.show_details()
student_2.update_age()
student_2.show_details()