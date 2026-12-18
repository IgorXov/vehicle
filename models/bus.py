from models.vehicle import Vehicle


class Bus(Vehicle):
    def __init__(self, brand, model, year, capacity, route):
        super().__init__(brand, model, year)
        self.capacity = capacity
        self.route = route

    def get_info(self):
        return f"{self.brand} {self.model} {self.year} Кол-во пассажиров: {self.capacity}, маршрут: {self.route} \nСкорость равна: {self.speed}\n"

    def move(self):
        return f"Автобус {self.brand} {self.model} (маршрут {self.route})\nвезёт {self.capacity} пассажиров со скоростью {self.speed} км/ч"
