import os
from google.cloud import bigquery
from data_dictionary import get_bq_schema

PROJECT_ID = os.getenv("GCP_PROJECT", "stone-album-475912-b9")
DATASET_ID = "raw_layer"
LOCATION = "asia-southeast1"

# (collection_name, table_name)
TABLES = [
    ("summary", "summary"),
    ("summary_unique_ips", "summary_unique_ips"),
    ("ip_locations", "ip_locations"),
]


def main():
    client = bigquery.Client(project=PROJECT_ID)

    # --- Dataset ---
    dataset_ref = bigquery.Dataset(f"{PROJECT_ID}.{DATASET_ID}")
    dataset_ref.location = LOCATION
    dataset = client.create_dataset(dataset_ref, exists_ok=True)
    print(f"Dataset ready: {dataset.full_dataset_id}")

    for coll_name, table_name in TABLES:
        table_id = f"{PROJECT_ID}.{DATASET_ID}.{table_name}"

        # Choose schema
        if table_name == "summary":
            schema = get_bq_schema("summary")
        else:
            # simple generic schema for now
            schema = [
                bigquery.SchemaField("_id", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("data", "STRING", mode="NULLABLE"),
            ]

        # Delete old table if it exists (option A)
        client.delete_table(table_id, not_found_ok=True)
        print(f"Deleted (if existed): {table_id}")

        table = bigquery.Table(table_id, schema=schema)
        table = client.create_table(table)
        print(f"Table created: {table.full_table_id}")


if __name__ == "__main__":
    main()
