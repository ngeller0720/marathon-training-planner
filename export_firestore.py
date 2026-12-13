from database import connect_firestore
import json

db = connect_firestore()

data = {}

for collection in ["workout_splits", "training_journal"]:

    data[collection] = {}

    for document in db.collection(collection).stream():

        data[collection][document.id] = document.to_dict()

with open("firestore_seed.json", "w") as file:

    json.dump(data, file, indent=4, default=str)

print("Firestore data exported successfully.")