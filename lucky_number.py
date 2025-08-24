import random

lucky_number = random.randint(1, 10)

while True:
	
	try:
		user_guess = int(input("Guess a number\n"))
		if user_guess > lucky_number:
			print("Lucky number is smaller")
		elif user_guess < lucky_number:
			print("Lucky number is higher")
		elif user_guess == lucky_number:
			print("congratulations! you won")
			break
	except ValueError:
		print("Please enter a valid number")

