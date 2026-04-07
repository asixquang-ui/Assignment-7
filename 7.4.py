import random

class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change):
        self.current_speed += change

        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
        if self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


# Create 10 cars
cars = []
for i in range(1, 11):
    max_speed = random.randint(150, 200)
    cars.append(Car(f"ABC-{i}", max_speed))

race_on = True
hours = 0

while race_on:
    hours += 1

    for car in cars:
        speed_change = random.randint(-10, 15)
        car.accelerate(speed_change)
        car.drive(1)

        if car.travelled_distance >= 10000:
            race_on = False

# Print results
print("\nRace finished in", hours, "hours\n")
print("{:<10} {:<10} {:<15} {:<15}".format(
    "Reg No", "MaxSpeed", "Speed", "Distance"))

for car in cars:
    print("{:<10} {:<10} {:<15} {:<15}".format(
        car.registration_number,
        car.max_speed,
        car.current_speed,
        int(car.travelled_distance)
    ))