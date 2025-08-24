'''
record = {
	"name": "jo",
	"level": "300L",
	"gender": "male"
	}
#record["gender"] = "female"
#print(record["gender"])
#print(record.get("level"))

print(record.items())

record.update({"state":"Taraba"})
print(record)

for i, j in record.items():
	print(f"{i} : {j}")

records = record.copy()
records["name"] = "King"

print(record)
print(records)
'''


students = {}
i = 0
while i < 3:
	name = input("Name\n")
	level = input("Level\n")
	score = float(input("Score\n"))
	student = {
	"Name": name,
	"Level": level,
	"Score": score,

	}
	i += 1
	students.update(student)
	
	print(students)
