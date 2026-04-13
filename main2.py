import json

with open("darbuotojai.json") as file:
    darbuotojai = json.load(file)

print(darbuotojai['lastName'])