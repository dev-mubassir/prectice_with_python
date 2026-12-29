import csv
from helperai import get_llm_response

f = open('siffty_users.csv', 'r')
reader = csv.DictReader(f)
list = []
for row in reader:
    # print(row)
    list.append(row)
f.close()
prompt = f"""{list} check the following list of users and return it with only name, email, and phone number in a csv format"""
l2 = get_llm_response(prompt)
print(l2)