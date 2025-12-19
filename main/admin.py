from django.contrib import admin
from .models import VehicleType, Vehicle, Route, Stop, Driver, Trip, StopTime, Fare

@admin.register(VehicleType)
class VehicleTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity')

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_number', 'vehicle_type', 'active')

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('route_code', 'name', 'transport_type')

@admin.register(Stop)
class StopAdmin(admin.ModelAdmin):
    list_display = ('name', 'address')

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'phone')

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('trip_code', 'route_name', 'start_time')

@admin.register(StopTime)
class StopTimeAdmin(admin.ModelAdmin):
    list_display = ('route_name', 'stop', 'arrival_time')

@admin.register(Fare)
class FareAdmin(admin.ModelAdmin):
    list_display = ('price', 'vehicle_type')