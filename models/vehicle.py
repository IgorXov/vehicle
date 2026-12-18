from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self._speed = 0

    @abstractmethod
    def move(self):
        return "123"

    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, value):
        if value < 0:
            raise ValueError("Скорость должна быть положительной")
        self._speed = value

    def accelerate(self, value):
        self.speed += value

    def brake(self, value):
        self.speed = max(self.speed - value, 0)

    def stop(self):
        self.speed = 0

    def get_info(self):
        return f"{self.brand} {self.model} {self.year} \nСкорость равна: {self.speed}\n"

    def __str__(self):
        return (f"Марка машины: {self.brand}\nМодель машины: {self.model}\nГод производства: {self.year}\nТекущая скорость машины: {self.speed}\n")