from google.cloud import bigquery
from data_dictionary import get_bq_schema   # your helper file

def trigger_bigquery_load(event, context):
    bucket = event['bucket']
    file_name = event['name']
    if file_name.endswith('/'):
        return

    table_name = file_name.split('/')[1]   # adjust to your path logic
    dataset_id = 'raw_layer'

    client = bigquery.Client()
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON,
        write_disposition=bigquery.WriteDisposition.WRITE_APPEND,
        ignore_unknown_values=True,
        max_bad_records=500,
    )

    uri = f'gs://{bucket}/{file_name}'
    load_job = client.load_table_from_uri(
        uri, f"{client.project}.{dataset_id}.{table_name}", job_config=job_config
    )
    load_job.result()  # wait for completion
    print(f"Loaded {uri} into {dataset_id}.{table_name}")


# gcloud functions deploy trigger_bigquery_load \
#   --runtime python311 \
#   --trigger-resource project6_de \
#   --trigger-event google.storage.object.finalize \
#   --region asia-southeast1

# gcloud functions deploy gcs_to_bq_loader \
#   --gen2 \
#   --runtime=python311 \
#   --region=asia-southeast1 \
#   --source=. \
#   --entry-point=trigger_bigquery_load \
#   --trigger-event-filters="type=google.cloud.storage.object.v1.finalized" \
#   --trigger-event-filters="bucket=project6_de" \
#   --set-env-vars=BQ_PROJECT=stone-album-475912-b9,BQ_DATASET=raw_layer,SOURCE_FORMAT=NEWLINE_DELIMITED_JSON

