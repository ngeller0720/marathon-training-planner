from database import connect_firestore
from datetime import datetime
import json

db = connect_firestore()

with open("firestore_seed.json", "r") as file:
    data = json.load(file)

for collection, documents in data.items():

    for document_id, fields in documents.items():

        if "journal_date" in fields:
            fields["journal_date"] = datetime.fromisoformat(
                fields["journal_date"]
            )

        db.collection(collection).document(document_id).set(fields)

print("Firestore seed data imported successfully.")