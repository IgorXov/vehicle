
from models.vehicle import Vehicle

# car = Vehicle("Toyota", "RG", 1998)
# car2 = Vehicle("Mercedec", "GT12", 2022)

# print(car.brand, car.model, car.year)
# print(car2.brand, car2.model, car2.year)
# print(car is car2)


# задание 3
# car.accelerate(5)
# print(car.get_info())
# car.brake(1)
# print(car.get_info())
# car.stop()
# print(car.get_info())

# car2.accelerate(10)
# print(car2.get_info())
# car2.brake(200)
# print(car2.get_info())

# car.accelerate(150)
# print(car.speed)
# car.accelerate(-250)
# print(car.speed)

#Задание 5
# print(car)
# print(car2)

# Задание 6
# new_car = Car("Lada", "MT42", 2008, 4)
# new_car.accelerate(150)
#
# print(new_car.get_info())
#
# new_car.brake(100)
# print(new_car)

# car = Vehicle("Toyota", "RG", 1998)
#
# # При попытке создать экземпляр Vehicle(...)
# # интерпретатор проверяет: все ли абстрактные методы переопределены
# # в конкретном классе. У Vehicle метод move() остаётся абстрактным,
# # поэтому ABCMeta.__call__ выбрасывает:

# car = Car("Toyota", "RG", 1998, 4)
# truck = Truck("Volvo", "FH16", 2021, 400)
# moto = Motorcycle("Yamaha", "R6", 2022, 0)


# vehicles = [car, truck, moto]
#
# car.accelerate(60)
# truck.accelerate(50)
# moto.accelerate(70)
#
# for vehicle in vehicles:
#     print(vehicle.move())
#     print(vehicle.get_info())
#
#
# Python ищет метод по фактическому типу объекта:
# type(v) → его класс → MRO до первого найденного определения. 
# Поэтому v.move() вызывает реализацию конкретного наследника 
# (Car.move, Truck.move и т.д.) автоматически, без isinstance().






from models import Car, Truck, Motorcycle, Bus
from garage import Garage
def main():
    car = Car("Toyota", "RG", 1998, 4)
    car2 = Car("Honda", "Civic", 2015, 4)
    truck = Truck("Volvo", "FH16", 2021, 400)
    truck2 = Truck("MAN", "TGX", 2019, 250)
    moto = Motorcycle("Yamaha", "R6", 2022, 600)
    moto2 = Motorcycle("BMW", "R1250GS", 2023, 1250)
    bus = Bus("LiAZ", "5292", 2019, 110, "№42")

    vehicles = [car, car2, truck, truck2, moto, moto2, bus]
    for v in vehicles:
        v.accelerate(50)
        print(v.get_info())
        print(v.move())

    garage = Garage()
    for v in vehicles:
        garage.add_vehicle(v)

    print("\nВсе ТС в гараже:")
    garage.show_all()

    print("\nПоиск по марке 'Toyota':")
    garage.find_by_brand("Toyota")


    print("\nТорможение и остановка:")
    car.brake(20)
    print(car.get_info())
    car.brake(100)
    print(car.get_info())
    truck.stop()
    print(truck.get_info())

    garage.remove_vehicle(car)
    print("\nПосле удаления Toyota RG:")
    garage.show_all()


if __name__ == "__main__":
    main()
# Результат:
# Toyota RG 1998 Кол-во дверей: 4
# Скорость равна: 50
#
# Машина едет по дороге со скоростью: 50
# Honda Civic 2015 Кол-во дверей: 4
# Скорость равна: 50
#
# Машина едет по дороге со скоростью: 50
# Volvo FH16 2021 max_load: 400
# Скорость равна: 50
#
# Грузовик везёт груз со скоростью: 50
# MAN TGX 2019 max_load: 250
# Скорость равна: 50
#
# Грузовик везёт груз со скоростью: 50
# Yamaha R6 2022 sidecar: 600
# Скорость равна: 50
#
# Мотоцикл едет по трассе со скоростью: 50
# BMW R1250GS 2023 sidecar: 1250
# Скорость равна: 50
#
# Мотоцикл едет по трассе со скоростью: 50
# LiAZ 5292 2019 Кол-во пассажиров: 110, маршрут: №42
# Скорость равна: 50
#
# Автобус LiAZ 5292 (маршрут №42)
# везёт 110 пассажиров со скоростью 50 км/ч
#
# Все ТС в гараже:
# Марка машины: Toyota
# Модель машины: RG
# Год производства: 1998
# Текущая скорость машины: 50
#
# Марка машины: Honda
# Модель машины: Civic
# Год производства: 2015
# Текущая скорость машины: 50
#
# Марка машины: Volvo
# Модель машины: FH16
# Год производства: 2021
# Текущая скорость машины: 50
#
# Марка машины: MAN
# Модель машины: TGX
# Год производства: 2019
# Текущая скорость машины: 50
#
# Марка машины: Yamaha
# Модель машины: R6
# Год производства: 2022
# Текущая скорость машины: 50
#
# Марка машины: BMW
# Модель машины: R1250GS
# Год производства: 2023
# Текущая скорость машины: 50
#
# Марка машины: LiAZ
# Модель машины: 5292
# Год производства: 2019
# Текущая скорость машины: 50
#
#
# Поиск по марке 'Toyota':
# Марка машины: Toyota
# Модель машины: RG
# Год производства: 1998
# Текущая скорость машины: 50
#
#
# Торможение и остановка:
# Toyota RG 1998 Кол-во дверей: 4
# Скорость равна: 30
#
# Toyota RG 1998 Кол-во дверей: 4
# Скорость равна: 0
#
# Volvo FH16 2021 max_load: 400
# Скорость равна: 0
#
#
# После удаления Toyota RG:
# Марка машины: Honda
# Модель машины: Civic
# Год производства: 2015
# Текущая скорость машины: 50
#
# Марка машины: Volvo
# Модель машины: FH16
# Год производства: 2021
# Текущая скорость машины: 0
#
# Марка машины: MAN
# Модель машины: TGX
# Год производства: 2019
# Текущая скорость машины: 50
#
# Марка машины: Yamaha
# Модель машины: R6
# Год производства: 2022
# Текущая скорость машины: 50
#
# Марка машины: BMW
# Модель машины: R1250GS
# Год производства: 2023
# Текущая скорость машины: 50
#
# Марка машины: LiAZ
# Модель машины: 5292
# Год производства: 2019
# Текущая скорость машины: 50


# car = Car("Toyota", "RG", 1998, 4)
# car2 = Car("Honda", "Civic", 2015, 4)
#
# truck = Truck("Volvo", "FH16", 2021, 400)
# truck2 = Truck("MAN", "TGX", 2019, 250)
#
# moto = Motorcycle("Yamaha", "R6", 2022, 0)
# moto2 = Motorcycle("BMW", "R1250GS", 2023, 1)
#
#
# gar = Garage()
# vehicles = [car, car2, truck, truck2 , moto, moto2]
#
# for vehicle in vehicles:
#     gar.vehicles.append(vehicle)

# gar.show_all()
# gar.find_by_brand("Volvo")

