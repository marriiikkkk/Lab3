from .allrepo import (
    VehicleType_repository,
    Vehicle_repository,
    Route_repository,
    Stop_repository,
    Driver_repository,
    Trip_repository,
    StopTime_repository,
    Fare_repository
)

class Repository_manager:
    def __init__(self):
        self.vehicle_types = VehicleType_repository()
        self.vehicles = Vehicle_repository()
        self.routes = Route_repository()
        self.stops = Stop_repository()
        self.drivers = Driver_repository()
        self.trips = Trip_repository()
        self.stop_times = StopTime_repository()
        self.fares = Fare_repository()