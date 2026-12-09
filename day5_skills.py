import json
import os

FILE_NAME = "skills.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        skills = json.load(file)
else:
    skills = []

new_skill = input("Enter a skill you are learning: ").strip()
skills.append(new_skill)

with open(FILE_NAME, "w") as file:
    json.dump(skills, file, indent=4)

print("All Saved Skills:", skills)