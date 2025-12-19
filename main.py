import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lab3.settings')
django.setup()

from main.repositories.repomanager import Repository_manager

def print_header(title):
    print(f"\n{'='*10} {title} {'='*10}")

def main():
    manager = Repository_manager()

    while True:
        print("\nМЕНЮ ТРАНСПОРТНОЇ СИСТЕМИ")
        print("1. Показати всі маршрути (Routes)")
        print("2. Показати всіх водіїв (Drivers)")
        print("3. Додати нового водія")
        print("4. Показати всі рейси (Trips)")
        print("5. Показати зупинки (Stops)")
        print("0. Вихід")
        
        choice = input("\nОберіть пункт меню: ")

        if choice == '1':
            print_header("Список Маршрутів")
            routes = manager.routes.get_all()
            if not routes:
                print("Маршрутів не знайдено.")
            for r in routes:
                print(f"[ID: {r.route_id}] {r.route_code}: {r.name} ({r.transport_type})")

        elif choice == '2':
            print_header("Список Водіїв")
            drivers = manager.drivers.get_all()
            if not drivers:
                print("Водіїв не знайдено.")
            for d in drivers:
                print(f"[ID: {d.drivers_id}] {d.first_name} {d.last_name} | Тел: {d.phone} | Досвід: {d.experience_years} років")

        elif choice == '3':
            print_header("Додавання нового водія")
            try:
                f_name = input("Введіть ім'я: ")
                l_name = input("Введіть прізвище: ")
                phone = input("Введіть телефон (унікальний): ")
                exp = int(input("Досвід роботи (років): "))
                new_driver_data = {
                    'first_name': f_name,
                    'last_name': l_name,
                    'phone': phone,
                    'experience_years': exp,
                    'hire_date': date.today()
                }
                
                manager.drivers.create(new_driver_data)
                print("Водія успішно додано в базу!")
            except Exception as e:
                print(f"Помилка при додаванні: {e}")

        elif choice == '4':
            print_header("Список Рейсів")
            trips = manager.trips.get_all()
            if not trips:
                print("Рейсів не знайдено.")
            for t in trips:
                print(f"Рейс {t.trip_code} | Маршрут: {t.route.name} | Автобус: {t.vehicle.vehicle_number}")

        elif choice == '5':
            print_header("Список Зупинок")
            stops = manager.stops.get_all()
            for s in stops:
                print(f"{s.name} ({s.address})")

        elif choice == '0':
            print("Вихід з програми...")
            break
        
        else:
            print("Невірний вибір, спробуйте ще раз.")

if __name__ == '__main__':
    main()