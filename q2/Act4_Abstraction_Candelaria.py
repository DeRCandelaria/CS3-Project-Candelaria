from abc import ABC, abstractmethod

class Sensor(ABC):
    @abstractmethod
    def get_reading(self):
        pass
    my_sensor = Sensor()
    @abstractmethod
    def describe(self):
        pass

class PHSensor(Sensor):
    def __init__(self, ph):
        self.ph = ph

    def get_reading(self):
        return self.ph

    def get_ph_type(self):
        if self.ph == 7:
            return "Neutral" 
        elif self.ph > 7:
            return "Basic"
        else:
            return "Acidic"

    def describe(self):
        return f"[pH Sensor] Reading: {self.get_reading()} pH ({self.get_ph_type()})"

class TempSensor(Sensor):
    def __init__(self, celcius):
        self.celcius = celcius

    def get_reading(self):
        return self.celcius

    def describe(self):
        return f"[Temperature Sensor] Reading: {self.get_reading()}°C"

my_sensors = [PHSensor(ph=1), TempSensor(celcius=24.5)]
print("--- Lab Inventory System ---")

for sensor in my_sensors:
    print(sensor.describe())

#7.2 is basic because anything that is higher or lower than 7 is basic or acidic respecitvely
