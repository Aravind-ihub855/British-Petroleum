import os
import json
from datetime import datetime
from dotenv import load_dotenv
from pymongo import MongoClient
from bson import ObjectId

# Load environment variables from .env
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path=env_path)

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "BP")

# Destination directory in react_frontend
OUTPUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "react_frontend", "src", "datasource"))

# JSON encoder helper for BSON objects like ObjectId and datetime
class MongoJSONEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, ObjectId):
            return str(o)
        if isinstance(o, datetime):
            return o.isoformat()
        return super().default(o)

def clean_document(doc):
    """Normalize _id and MongoDB fields for clean JSON consumption."""
    if not doc:
        return doc
    if "_id" in doc:
        if "id" not in doc:
            doc["id"] = str(doc["_id"])
        doc["_id"] = str(doc["_id"])
    
    # Recursively format nested datetimes or ObjectIds if any
    for k, v in list(doc.items()):
        if isinstance(v, ObjectId):
            doc[k] = str(v)
        elif isinstance(v, datetime):
            doc[k] = v.isoformat()
        elif isinstance(v, dict):
            doc[k] = clean_document(v)
        elif isinstance(v, list):
            doc[k] = [clean_document(item) if isinstance(item, dict) else (str(item) if isinstance(item, ObjectId) else (item.isoformat() if isinstance(item, datetime) else item)) for item in v]
    return doc

def export_collections():
    print(f"Connecting to MongoDB database: {DATABASE_NAME}...")
    client = MongoClient(MONGODB_URI)
    db = client[DATABASE_NAME]

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Output directory established: {OUTPUT_DIR}")

    collections = [
        "users",
        "stores",
        "vendors",
        "products",
        "inventory",
        "purchase_orders",
        "vendor_issues",
        "recommendations",
    ]

    summary = {}

    for collection_name in collections:
        coll = db[collection_name]
        docs = list(coll.find({}))
        cleaned_docs = [clean_document(doc) for doc in docs]

        output_filepath = os.path.join(OUTPUT_DIR, f"{collection_name}.json")
        with open(output_filepath, "w", encoding="utf-8") as f:
            json.dump(cleaned_docs, f, cls=MongoJSONEncoder, indent=2, ensure_ascii=False)

        summary[collection_name] = len(cleaned_docs)
        print(f"Exported {len(cleaned_docs)} records from collection '{collection_name}' -> {output_filepath}")

    print("\nData export completed successfully!")
    print("Summary of exported collections:")
    for k, v in summary.items():
        print(f"  - {k}: {v} items")

if __name__ == "__main__":
    export_collections()
