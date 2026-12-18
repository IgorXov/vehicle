from models.vehicle import Vehicle


class Motorcycle(Vehicle):
    def __init__(self, brand, model, year, has_sidecar):
        super().__init__(brand, model, year)
        self.has_sidecar = has_sidecar

    def get_info(self):
        return f"{self.brand} {self.model} {self.year} sidecar: {self.has_sidecar} \nСкорость равна: {self.speed}\n"

    def move(self):
        return f"Мотоцикл едет по трассе со скоростью: {self.speed}"
