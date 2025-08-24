def password():
	user = input("Password\n")
	has_digit = False
	has_alpha = False
	for char in user:
		if char.isdigit():
			has_digit = True
		if char.isalpha():
			has_alpha = True
	if has_digit and has_alpha and len(user) > 5:
		print("Strong")
password()
