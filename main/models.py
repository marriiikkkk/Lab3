from django.db import models

class VehicleType(models.Model):
    vehicle_type_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    capacity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'vehicle_types'
    def __str__(self): 
        return self.name

class Vehicle(models.Model):
    vehicle_id = models.AutoField(primary_key=True)
    vehicle_number = models.CharField(unique=True, max_length=45)
    active = models.IntegerField()
    description = models.CharField(max_length=45)
    vehicle_type = models.ForeignKey(VehicleType, models.DO_NOTHING, db_column='vehicle_types_vehicle_type_id')

    class Meta:
        managed = False
        db_table = 'vehicles'
        unique_together = (('vehicle_id', 'vehicle_type'),)
    def __str__(self): 
        return self.vehicle_number

class Route(models.Model):
    route_id = models.AutoField(primary_key=True)
    route_code = models.CharField(max_length=45)
    name = models.CharField(max_length=45)
    transport_type = models.CharField(max_length=45)
    active = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'routes'
    def __str__(self): 
        return self.name

class Stop(models.Model):
    stop_id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=45)
    name = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    stopscol = models.IntegerField()
    wheelchair_accessibility = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'stops'
    def __str__(self): 
        return self.name

class Driver(models.Model):
    drivers_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=45)
    last_name = models.CharField(max_length=45)
    phone = models.CharField(unique=True, max_length=45)
    experience_years = models.IntegerField()
    hire_date = models.DateField()

    class Meta:
        managed = False
        db_table = 'drivers'
    def __str__(self): 
        return f"{self.first_name} {self.last_name}"

class Trip(models.Model):
    trip_id = models.AutoField(primary_key=True)
    trip_code = models.CharField(max_length=45)
    route_name = models.CharField(max_length=45)
    direction = models.IntegerField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    wheelchair_accessibility = models.IntegerField()
    route = models.ForeignKey(Route, models.DO_NOTHING, db_column='routes_route_id')
    vehicle = models.ForeignKey(Vehicle, models.DO_NOTHING, db_column='vehicles_vehicle_id')
    driver = models.ForeignKey(Driver, models.DO_NOTHING, db_column='drivers_drivers_id')

    class Meta:
        managed = False
        db_table = 'trips'
    def __str__(self): 
        return self.trip_code

class StopTime(models.Model):
    stop_time_id = models.AutoField(primary_key=True)
    route_name = models.CharField(max_length=45)
    stop_sequence = models.IntegerField()
    arrival_time = models.TimeField()
    departure_time = models.TimeField()
    stop = models.ForeignKey(Stop, models.DO_NOTHING, db_column='stops_stop_id')
    trip = models.ForeignKey(Trip, models.DO_NOTHING, db_column='trips_trip_id')
    class Meta:
        managed = False
        db_table = 'stop_times'
        unique_together = (('stop_time_id', 'stop', 'trip'),)

class Fare(models.Model):
    fare_id = models.AutoField(primary_key=True)
    price = models.DecimalField(max_digits=4, decimal_places=2)
    valid_from = models.DateField()
    valid_to = models.DateField()
    vehicle_type = models.ForeignKey(VehicleType, models.DO_NOTHING, db_column='vehicle_types_vehicle_type_id')
    class Meta:
        managed = False
        db_table = 'fares'