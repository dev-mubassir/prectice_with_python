import csv

f = open('siffty_users.csv', 'r')
reader = csv.DictReader(f)
list = []
for row in reader:
    # print(row)
    list.append(row)
f.close()

# print(list[2])
list_filtered = []
for tell in list:
    if tell["Name"] == "Mubassir Shah":
        list_filtered.append(tell)
    else: 
            print("not found")

print(tell)