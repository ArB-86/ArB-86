records = [
    {"id": "q1", "page": 2, "question": "Solve x + 2 = 5"},
    {"id": "q1", "page": 3, "question": ""},
]
seen = set()
for record in records:
    errors = []
    if record["id"] in seen:
        errors.append("duplicate ID")
    if not record["question"].strip():
        errors.append("empty question")
    if record["page"] < 1:
        errors.append("invalid page")
    seen.add(record["id"])
    print(record["id"], errors or "OK")
