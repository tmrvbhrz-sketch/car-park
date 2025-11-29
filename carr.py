from operator import contains
import json


class User:
    def __init__(self, name, phone, seria, age):
        self.name = name
        self.phone = phone
        self.seria = seria
        self.age = age

    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "seria": self.seria,
            "age": self.age
        }


class Car:
    def __init__(self, model, brand, year, seria):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_activate = True
        self.is_rented = False

    def to_dict(self):
        return {
            "model": self.model,
            "brand": self.brand,
            "year": self.year,
            "seria": self.seria,
            "is_activate": self.is_activate,
            "is_rented": self.is_rented
        }


class Order:
    def __init__(self, user_id, car_id, date_start, date_end):
        self.user_id = user_id
        self.car_id = car_id
        self.date_start = date_start
        self.date_end = date_end
        self.is_active = True

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "car_id": self.car_id,
            "date_start": self.date_start,
            "date_end": self.date_end,
            "is_active": self.is_active
        }


class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []

    def print_json(self, data):
        print(json.dumps(data, indent=4, ensure_ascii=False))

    def find_user(self, seria):
        return next((u for u in self.users if u.seria == seria), None)

    def find_car(self, seria):
        return next((c for c in self.cars if c.seria == seria), None)

    def add_user(self, user: User):
        self.users.append(user)
        self.print_json({"xabar": "foydalanuvchi qo'shildi", "foydalanuvchi": user.to_dict()})

    def add_car(self, car: Car):
        self.cars.append(car)
        self.print_json({"xabar": "mashina qo'shildi", "mashina": car.to_dict()})

    def edit_car(self, seria, model=None, brand=None, year=None):
        car = self.find_car(seria)
        if not car:
            return self.print_json({"xato": "mashina topilmadi"})

        if model: car.model = model
        if brand: car.brand = brand
        if year: car.year = year

        self.print_json({"xabar": "mashina yangilandi", "mashina": car.to_dict()})

    def all_cars(self):
        self.print_json([c.to_dict() for c in self.cars])

    def rented_cars(self):
        rented = [c.to_dict() for c in self.cars if c.is_rented]
        self.print_json(rented)

    def rent_car(self, user_seria, car_seria, date_start, date_end):
        user = self.find_user(user_seria)
        car = self.find_car(car_seria)

        if not user:
            return self.print_json({"xato": "foydalanuvchi topilmadi"})
        if not car:
            return self.print_json({"xato": "mashina topilmadi"})
        if car.is_rented:
            return self.print_json({"xato": "mashina allaqachon ijarada"})

        order = Order(user_seria, car_seria, date_start, date_end)
        self.orders.append(order)
        car.is_rented = True

        self.print_json({"xabar": "mashina ijaraga berildi", "order": order.to_dict()})

    def return_car(self, car_seria):
        car = self.find_car(car_seria)

        if not car:
            return self.print_json({"xato": "mashina topilmadi"})
        if not car.is_rented:
            return self.print_json({"xato": "mashina ijarada emas"})

        car.is_rented = False

        for order in self.orders:
            if order.car_id == car_seria and order.is_active:
                order.is_active = False

        self.print_json({"xabar": "mashina qaytarildi", "mashina": car.to_dict()})
park = Park("avto park")

while True:
    print("\n--- avto park ---")
    print("1. Mashina qo‘shish")
    print("2. Mashinani tahrirlash")
    print("3. Barcha mashinalarni ko‘rish")
    print("4. Mashinani ijaraga berish")
    print("5. Ijaradagi mashinalarni ko‘rish")
    print("6. Mashinani qaytarish")
    print("0. Chiqish")

    tanlov = input("Tanlovni kiriting: ")

    if tanlov == "1":
        model = input("Model: ")
        brand = input("Brand: ")
        year = input("Yil: ")
        seria = input("Seriya raqami: ")

        park.add_car(Car(model, brand, year, seria))


    elif tanlov == "2":
        seria = input("Tahrirlanadigan mashina seriyasi: ")
        model = input("Yangi model (bo‘sh qoldirsangiz o‘zgarmaydi): ")
        brand = input("Yangi brand: ")
        year = input("Yangi yil: ")

        park.edit_car(seria, model or None, brand or None, year or None)


    elif tanlov == "3":
        park.all_cars()


    elif tanlov == "4":
        user_id = input("Foydalanuvchi seriyasi: ")
        car_id = input("Mashina seriyasi: ")
        d1 = input("Boshlanish sanasi (yyyy-mm-dd): ")
        d2 = input("Tugash sanasi (yyyy-mm-dd): ")

        park.rent_car(user_id, car_id, d1, d2)


    elif tanlov == "5":
        park.rented_cars()


    elif tanlov == "6":
        seria = input("Qaytarilayotgan mashina seriyasi: ")
        park.return_car(seria)


    elif tanlov == "0":
        print("Dastur yakunlandi.")
        break

    else:
        print("Noto‘g‘ri tanlov!")
