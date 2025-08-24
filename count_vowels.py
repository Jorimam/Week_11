def count_vowels(text, vowels = "aeiou"):
	count = []
	for i in text:
		if i in vowels:
			count.append(i)
	print(len(count))
	print(count)
count_vowels("Python is fun")
	
