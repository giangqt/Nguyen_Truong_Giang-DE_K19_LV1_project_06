#!/usr/bin/env python3
"""
scan_summary_schema.py

Sample a big JSONL file in GCS (e.g. your 'summary' export) and infer:
 - field names (including nested fields)
 - approximate BigQuery types / modes

Output:
 1) A tree view of the structure
 2) A BigQuery-style schema JSON you can copy into data_dictionary.py
"""

import json
from typing import Any, Dict

from google.cloud import storage

# -------------------------------------------------------------------
# CONFIG – EDIT THIS PART
# -------------------------------------------------------------------

GCS_URI = "gs://project6_de/mongo_exports/summary/countly_summary_20251125_131841.jsonl"

MAX_RECORDS = 200000

# -------------------------------------------------------------------
# Schema inference helpers
# -------------------------------------------------------------------


def parse_gcs_uri(uri: str) -> tuple[str, str]:
    assert uri.startswith("gs://"), f"Not a GCS URI: {uri}"
    without_scheme = uri[5:]
    parts = without_scheme.split("/", 1)
    bucket = parts[0]
    blob = parts[1] if len(parts) > 1 else ""
    return bucket, blob


def merge_schema(node: Dict[str, Any], value: Any) -> None:
    """
    Recursively merge the structure of `value` into `node`.

    node structure:
      {
        "__kind__": "record" | "array" | "scalar",
        "fields": {name -> node},      # for record
        "items": node,                 # for array
        "types": set([...])            # for scalar
      }
    """
    if value is None:
        # we only care that it can be NULL -> BigQuery mode stays NULLABLE
        node.setdefault("__nullable__", True)
        return

    if isinstance(value, dict):
        node.setdefault("__kind__", "record")
        node.setdefault("fields", {})
        for k, v in value.items():
            child = node["fields"].setdefault(k, {})
            merge_schema(child, v)

    elif isinstance(value, list):
        node.setdefault("__kind__", "array")
        node.setdefault("items", {})
        # sample items in the array too
        for item in value:
            merge_schema(node["items"], item)

    else:
        node.setdefault("__kind__", "scalar")
        types = node.setdefault("types", set())
        types.add(type(value).__name__)


def pick_bq_type(types: set[str]) -> str:
    """
    Map observed Python types to a BigQuery type, roughly.
    """
    if not types:
        return "STRING"

    # Normalise type names (depends on CPython naming, but ok here)
    if types == {"bool"}:
        return "BOOL"
    if types <= {"int"}:
        return "INT64"
    if types <= {"int", "float"} or types == {"float"}:
        return "FLOAT"
    # If we see mixed or unexpected -> treat as STRING
    return "STRING"


def node_to_bq(name: str, node: Dict[str, Any], mode: str = "NULLABLE") -> Dict[str, Any]:
    kind = node.get("__kind__")

    if kind == "record":
        fields = [
            node_to_bq(child_name, child_node)
            for child_name, child_node in sorted(node.get("fields", {}).items())
        ]
        return {"name": name, "type": "RECORD", "mode": mode, "fields": fields}

    if kind == "array":
        # Repeated of whatever is inside items
        item_node = node.get("items", {})
        item_kind = item_node.get("__kind__")
        if item_kind in ("record", "array"):
            # Array of objects -> REPEATED RECORD (possibly nested more)
            return node_to_bq(name, item_node, mode="REPEATED")
        else:
            # Array of scalars
            t = pick_bq_type(item_node.get("types", set()))
            return {"name": name, "type": t, "mode": "REPEATED"}

    # scalar
    t = pick_bq_type(node.get("types", set()))
    return {"name": name, "type": t, "mode": mode}


def tree_to_bq(root: Dict[str, Any]) -> list[Dict[str, Any]]:
    """
    Root is an implicit record with fields at root["fields"].
    """
    fields = root.get("fields", {})
    return [node_to_bq(name, node) for name, node in sorted(fields.items())]


def print_tree(node: Dict[str, Any], indent: int = 0, name: str = "root") -> None:
    kind = node.get("__kind__")
    spacer = "  " * indent

    if kind == "record":
        print(f"{spacer}{name} (OBJECT)")
        for k, child in sorted(node.get("fields", {}).items()):
            print_tree(child, indent + 1, k)

    elif kind == "array":
        print(f"{spacer}{name} (ARRAY)")
        print_tree(node.get("items", {}), indent + 1, name + "[]")

    else:
        types = ", ".join(sorted(node.get("types", [])))
        print(f"{spacer}{name}: {types or 'unknown'}")


# -------------------------------------------------------------------
# Main
# -------------------------------------------------------------------


def main() -> None:
    bucket_name, blob_name = parse_gcs_uri(GCS_URI)
    print(f"Scanning schema from: bucket={bucket_name} blob={blob_name}")

    storage_client = storage.Client()
    blob = storage_client.bucket(bucket_name).blob(blob_name)

    schema_root: Dict[str, Any] = {}
    count = 0

    # Stream the file without downloading everything
    with blob.open("rt") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                doc = json.loads(line)
            except json.JSONDecodeError:
                # skip bad lines
                continue

            merge_schema(schema_root, doc)
            count += 1
            if count >= MAX_RECORDS:
                break

    print(f"\nScanned {count} documents (MAX_RECORDS = {MAX_RECORDS})\n")

    print("=== STRUCTURE TREE (human friendly) ===")
    print_tree(schema_root)

    print("\n=== BigQuery-style schema suggestion (JSON) ===\n")
    bq_schema = tree_to_bq(schema_root)
    # Convert sets etc. to JSON-safe structure
    print(json.dumps(bq_schema, indent=2))


if __name__ == "__main__":
    main()
