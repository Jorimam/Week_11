cars = []
'''
i = 0
while i < 3:
	car = input("Enter car name\n")
	cars.append(car)
	i += 1
print(cars)
'''

for car in range(len(cars)):
	if len(cars) < 3:
		car = input("Enter car\n")
		cars.append(car)
print(cars)
