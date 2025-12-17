"""
Central place to define the schemas for all raw_layer tables.

You can tweak/extend the DATA_DICTIONARY below to match the
exact MongoDB / JSON structure for each collection.
"""

DATA_DICTIONARY = {
    "summary": [
        {
            "name": "_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "api_version",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "cart_products",
            "type": "RECORD",
            "mode": "REPEATED",
            "fields": [
                {
                    "name": "amount",
                    "type": "STRING",
                    "mode": "NULLABLE"
                },
                {
                    "name": "currency",
                    "type": "STRING",
                    "mode": "NULLABLE"
                },
                {
                    "name": "option",
                    "type": "RECORD",
                    "mode": "REPEATED",
                    "fields": [
                        {"name": "option_id", "type": "STRING", "mode": "NULLABLE"},
                        {"name": "option_label", "type": "STRING", "mode": "NULLABLE"},
                        {"name": "value_id", "type": "STRING", "mode": "NULLABLE"},
                        {"name": "value_label", "type": "STRING", "mode": "NULLABLE"}
                    ]
                },
                {
                    "name": "price",
                    "type": "STRING",
                    "mode": "NULLABLE"
                },
                {
                    "name": "product_id",
                    "type": "STRING",
                    "mode": "NULLABLE"
                }
            ]
        },
        {
            "name": "cat_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "collect_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "collection",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "currency",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "current_url",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "device_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "email_address",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "ip",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "is_paypal",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "key_search",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "local_time",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "option",
            "type": "RECORD",
            "mode": "REPEATED",
            "fields": [
                {
                        "mode": "NULLABLE",
                        "name": "option_label",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "option_id",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "value_label",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "value_id",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "quality",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "quality_label",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "alloy",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "diamond",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "shapediamond",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "stone",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "pearlcolor",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "finish",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "price",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "category_id",
                        "type": "STRING"
                    },
					{
                        "mode": "NULLABLE",
                        "name": "category id",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "Kollektion",
                        "type": "STRING"
                    },
                    {
                        "mode": "NULLABLE",
                        "name": "kollektion_id",
                        "type": "STRING"
                    }
            ]
        },
        {
            "name": "order_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "price",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "product_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "recommendation",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "recommendation_clicked_position",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "recommendation_product_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "recommendation_product_position",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "referrer_url",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "resolution",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "show_recommendation",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "store_id",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "time_stamp",
            "type": "INTEGER",
            "mode": "NULLABLE"
        },
        {
            "name": "user_agent",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "user_id_db",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "utm_medium",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "utm_source",
            "type": "STRING",
            "mode": "NULLABLE"
        },
        {
            "name": "viewing_product_id",
            "type": "STRING",
            "mode": "NULLABLE"
        }
    ]
}


# -------------------------------------------------------------------
# Helper to convert the above dictionary into BigQuery SchemaField list
# -------------------------------------------------------------------

from google.cloud import bigquery


def _make_schema_field(field_dict: dict) -> bigquery.SchemaField:
    """Recursively convert one field definition dict -> SchemaField."""
    sub_fields = [
        _make_schema_field(sub) for sub in field_dict.get("fields", [])
    ]
    return bigquery.SchemaField(
        name=field_dict["name"],
        field_type=field_dict["type"],
        mode=field_dict.get("mode", "NULLABLE"),
        fields=sub_fields,
    )


def get_bq_schema(table_name: str) -> list[bigquery.SchemaField]:
    """
    Return a list[SchemaField] for the given table name
    (e.g. "summary", "summary_unique_ips", "ip_locations").
    """
    if table_name not in DATA_DICTIONARY:
        raise KeyError(f"Unknown table name in DATA_DICTIONARY: {table_name}")
    return [_make_schema_field(f) for f in DATA_DICTIONARY[table_name]]


