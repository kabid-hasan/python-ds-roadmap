import json

student = {
    "name": "Kabid",
    "goal": "AI Engineer",
    "target_salary": 1000
}


with open("profile.json", "w") as file:
    json.dump(student, file, indent=4)


with open("profile.json", "r") as file:
    loaded_data = json.load(file)

print("Saved Goal:", loaded_data["goal"])