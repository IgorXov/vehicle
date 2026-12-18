from models.vehicle import Vehicle


class Car(Vehicle):
    def __init__(self, brand, model, year, doors):
        super().__init__(brand, model, year)
        self.doors = doors

    def get_info(self):
        return f"{self.brand} {self.model} {self.year} Кол-во дверей: {self.doors} \nСкорость равна: {self.speed}\n"

    def move(self):
        return f"Машина едет по дороге со скоростью: {self.speed}"
