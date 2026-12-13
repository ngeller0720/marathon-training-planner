from database import connect_firestore
from google.cloud.firestore_v1.base_query import FieldFilter
from google.cloud.firestore_v1.query_profile import ExplainOptions

db = connect_firestore()

query = db.collection("training_journal") \
    .where(filter=FieldFilter("runner_id", "==", 3)) \
    .order_by("journal_date", direction="DESCENDING") \
    .limit(3)

results = query.get(
    explain_options=ExplainOptions(analyze=True)
)

metrics = results.get_explain_metrics()

print("INDEXES USED:")
print(metrics.plan_summary.indexes_used)

print("\nEXECUTION STATISTICS:")
print(metrics.execution_stats)

print("\nDOCUMENTS RETURNED:")

for document in results:
    print(document.id)