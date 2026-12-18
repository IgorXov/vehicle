from models.vehicle import Vehicle


class Truck(Vehicle):
    def __init__(self, brand, model, year, max_load):
        super().__init__(brand, model, year)
        self.max_load = max_load

    def get_info(self):
        return f"{self.brand} {self.model} {self.year} max_load: {self.max_load} \nСкорость равна: {self.speed}\n"

    def move(self):
        return f"Грузовик везёт груз со скоростью: {self.speed}"
