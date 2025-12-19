from main.models import VehicleType, Vehicle, Route, Stop, Driver, Trip, StopTime, Fare
from main.repositories.baserepo import BaseRepository

class VehicleType_repository(BaseRepository):
    def __init__(self): super().__init__(VehicleType)

class Vehicle_repository(BaseRepository):
    def __init__(self): super().__init__(Vehicle)

class Route_repository(BaseRepository):
    def __init__(self): super().__init__(Route)

class Stop_repository(BaseRepository):
    def __init__(self): super().__init__(Stop)

class Driver_repository(BaseRepository):
    def __init__(self): super().__init__(Driver)

class Trip_repository(BaseRepository):
    def __init__(self): super().__init__(Trip)

class StopTime_repository(BaseRepository):
    def __init__(self): super().__init__(StopTime)

class Fare_repository(BaseRepository):
    def __init__(self): super().__init__(Fare)