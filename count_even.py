def count_even(numbers):
	count = []
	for number in numbers:
		if number % 2 == 0:
			count.append(number)
	print(len(count))
	print(count)
count_even([1,2,4,6,7,9,8])
