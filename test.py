class Person:
    def __init__(self):
        self.name = ""
        self.age = ""
        self.city = ""
        self.country = ""
        

    def get_name(self):
        self.name = input("Enter your name: ")
        print("Name saved succesclass Person:")
    def __init__(self):
        self.name = ""
        self.age = ""
        self.city = ""
        self.country = ""

    def get_name(self):
        self.name = input("Enter your name: ")
        print(f"Name saved successfully {self.name}.")
    def get_age(self):
        self.age = input("Enter your age: ")
        print(f"Age saved successfully {self.age}.")

    def get_city(self):
        self.city = input("Enter your city: ")
        print(f"City saved successfully {self.city}.")

    def get_country(self):
        self.country = input("Enter your country: ")
        print(f"Country saved successfully {self.country}.")

    def details(self):
        print("\n----- Person Details -----")
        print("Name    :", self.name)
        print("Age     :", self.age)
        print("City    :", self.city)
        print("Country :", self.country)


p1 = Person()

p1.get_name()
p1.get_age()
p1.get_city()
p1.get_country()

p1.details()

