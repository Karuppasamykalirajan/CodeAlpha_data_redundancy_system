from db import cursor, conn
from validator import preprocess, generate_hash, similarity

def insert_data(new_data):
    # Preprocess input
    clean = preprocess(new_data)
    new_hash = generate_hash(clean)

    # Fetch existing data
    cursor.execute("SELECT content FROM records")
    existing = cursor.fetchall()

    # False positive detection
    for row in existing:
        if similarity(clean, row[0]) > 90:
            return " False Positive Detected"

    # Insert if unique
    try:
        cursor.execute(
            "INSERT INTO records (content, hash) VALUES (?, ?)",
            (clean, new_hash)
        )
        conn.commit()
        return "✅ Unique Data Stored"
    except:
        return "❌ Duplicate Data Rejected"

# Run continuously
while True:
    data = input("Enter data (or exit): ")
    if data.lower() == "exit":
        break
    print(insert_data(data))
