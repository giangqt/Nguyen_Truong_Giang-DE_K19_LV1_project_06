import os
import json
import logging
from datetime import datetime
from typing import Optional, Dict, Any

from pymongo import MongoClient
from pymongo.cursor import Cursor
from google.cloud import storage

# =============== CONFIG ===============

# If you run this INSIDE the VM where Mongo is installed:
MONGO_URI = os.getenv("MONGO_URI", "mongodb://34.87.82.13:27017/")
MONGO_DB = os.getenv("MONGO_DB", "countly")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "summary")
GCS_BUCKET = os.getenv("GCS_BUCKET", "project6_de")
BATCH_SIZE = int(os.getenv("BATCH_SIZE", "200000"))
EXPORT_FORMAT = os.getenv("EXPORT_FORMAT", "jsonl")  
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# =====================================


def setup_logging() -> None:
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s [%(levelname)s] %(message)s",
    )


def get_mongo_cursor(query: Optional[Dict[str, Any]] = None) -> Cursor:
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DB]
    coll = db[MONGO_COLLECTION]

    if query is None:
        query = {}

    logging.info(
        "Querying MongoDB: db=%s, coll=%s, query=%s",
        MONGO_DB, MONGO_COLLECTION, query
    )
    cursor = coll.find(query, no_cursor_timeout=True).batch_size(BATCH_SIZE)
    return cursor


def export_cursor_to_local_jsonl(cursor: Cursor, local_path: str) -> int:
    count = 0
    with open(local_path, "w", encoding="utf-8") as f:
        for doc in cursor:
            if "_id" in doc:
                doc["_id"] = str(doc["_id"])
            line = json.dumps(doc, default=str)
            f.write(line + "\n")
            count += 1
            if count % BATCH_SIZE == 0:
                logging.info("Exported %d documents so far...", count)
    return count


def upload_to_gcs(local_path: str, bucket_name: str, collection_name: str) -> str:
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)

    filename = os.path.basename(local_path)
    # Folder per collection
    blob_name = f"mongo_exports/{collection_name}/{filename}"
    blob = bucket.blob(blob_name)

    logging.info("Uploading %s to gs://%s/%s", local_path, bucket_name, blob_name)
    blob.upload_from_filename(local_path)

    logging.info("Upload completed.")
    return f"gs://{bucket_name}/{blob_name}"


def export_to_gcs(query: Optional[Dict[str, Any]] = None) -> None:
    setup_logging()
    logging.info("Starting export_to_gcs job")

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    local_dir = "/tmp/mongo_exports"
    os.makedirs(local_dir, exist_ok=True)
    local_file = os.path.join(
        local_dir,
        f"{MONGO_DB}_{MONGO_COLLECTION}_{timestamp}.jsonl"
    )

    cursor = None
    try:
        cursor = get_mongo_cursor(query)
        total = export_cursor_to_local_jsonl(cursor, local_file)
        logging.info("Finished exporting %d documents to %s", total, local_file)

        if total == 0:
            logging.warning("No documents exported – skipping GCS upload.")
            return

        gcs_uri = upload_to_gcs(local_file, GCS_BUCKET, MONGO_COLLECTION)
        logging.info("Export job finished successfully. File: %s", gcs_uri)

    except Exception as e:
        logging.exception("Export job FAILED: %s", e)
        raise
    finally:
        if cursor is not None:
            cursor.close()
            logging.info("Mongo cursor closed.")


if __name__ == "__main__":
    export_to_gcs()


# export MONGO_COLLECTION="summary"
# python3 export_to_gcs.py