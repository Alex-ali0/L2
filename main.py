from random import choice
class Car:

    def __init__(self, year="1989", color="black", car_brand = "mercedes"):
        self.year = year
        self.color = color
        self.car_brand = car_brand
    def info(self):
        return f"\nМарка автомобиля: {self.car_brand},\nцвет: {self.color},\nгод выпуска: {self.year}"

car1 = Car()
car1.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car1.color = choice(["pink", "green", "red", "gray", "orange","black"])
car1.car_brand = "BMW"
car1.info()

car2 = Car()
car2.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car2.color = choice(["pink", "green", "red", "gray", "orange","black"])
car2.car_brand = "lamborghini"
car2.info()

car3 = Car()
car3.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car3.color = choice(["pink", "green", "red", "gray", "orange","black"])
car3.car_brand = "Volvo"
car3.info()

car4 = Car()
car4.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car4.color = choice(["pink", "green", "red", "gray", "orange","black"])
car4.car_brand = "Volkswagen"
car4.info()

car5 = Car()
car5.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car5.color = choice(["pink", "green", "red", "gray", "orange","black"])
car5.car_brand = "Toyota"
car5.info()

car6 = Car()
car6.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car6.color = choice(["pink", "green", "red", "gray", "orange","black"])
car6.car_brand = "Skoda"
car6.info()

car7 = Car()
car7.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car7.color = choice(["pink", "green", "red", "gray", "orange","black"])
car7.car_brand = "Renault"
car7.info()

car8 = Car()
car8.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car8.color = choice(["pink", "green", "red", "gray", "orange","black"])
car8.car_brand = "Nissan"
car8.info()

car9 = Car()
car9.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car9.color = choice(["pink", "green", "red", "gray", "orange","black"])
car9.car_brand = "Audi"
car9.info()

car10 = Car()
car10.year = choice(["1902", "1823", "2020", "1990", "1992","1899"])
car10.color = choice(["pink", "green", "red", "gray", "orange","black"])
car10.car_brand = "Honda"
car10.info()
