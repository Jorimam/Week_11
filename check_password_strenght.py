
def check_password_strenght():
	password = input("Enter password\n")
	has_alpha = False
	has_digit = False
	for char in password:
		if char.isdigit():
			has_digit = True
		if char.isalpha():
			has_alpha = True
	if has_digit and has_alpha and len(password) > 10:
		print("Strong")
	elif len(password) < 6:
		print("Weak")
	elif 5 < len(password) < 11:
		print("Medium")
	else:
		print("Password above ten characters should contain both numbers and letters")
while True:
	check_password_strenght()
