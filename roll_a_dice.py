import random


while True:
	roll = input("Roll a dice (y/n)\n").lower()

	if roll == "y":
		print("Let the games begin")
		die1 = random.randint(1, 6)
		die2 = random.randint(1, 6)
		print(f"{die1}, {die2}")
	elif roll == "n":
		print("Thank you for playing")
		break
	else:
		print("Invalid input")


