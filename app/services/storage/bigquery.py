from typing import List, Dict, Any
from google.cloud import bigquery
from ..config import settings

def ensure_tables():
    client = bigquery.Client(project=settings.PROJECT_ID)
    dataset_id = f"{settings.PROJECT_ID}.{settings.BQ_DATASET}"
    client.create_dataset(dataset_id, exists_ok=True)

    schemas = {
        settings.BQ_TABLE_REQUIREMENTS: [
            bigquery.SchemaField("id","STRING",mode="REQUIRED"),
            bigquery.SchemaField("title","STRING"),
            bigquery.SchemaField("text","STRING"),
            bigquery.SchemaField("source","STRING"),
            bigquery.SchemaField("regulation_tags","STRING",mode="REPEATED"),
            bigquery.SchemaField("risk_level","STRING"),
        ],
        settings.BQ_TABLE_TESTS: [
            bigquery.SchemaField("id","STRING",mode="REQUIRED"),
            bigquery.SchemaField("requirement_id","STRING"),
            bigquery.SchemaField("title","STRING"),
            bigquery.SchemaField("steps","STRING",mode="REPEATED"),
            bigquery.SchemaField("expected_results","STRING",mode="REPEATED"),
            bigquery.SchemaField("data_sets","JSON"),
            bigquery.SchemaField("risk_controls","STRING",mode="REPEATED"),
            bigquery.SchemaField("standard_refs","STRING",mode="REPEATED"),
            bigquery.SchemaField("priority","STRING"),
        ],
        settings.BQ_TABLE_LINKS: [
            bigquery.SchemaField("from_id","STRING"),
            bigquery.SchemaField("to_id","STRING"),
            bigquery.SchemaField("type","STRING"),
        ]
    }

    for table, schema in schemas.items():
        table_id = f"{dataset_id}.{table}"
        t = bigquery.Table(table_id, schema=schema)
        client.create_table(t, exists_ok=True)

def insert_rows(table:str, rows:List[Dict[str,Any]]):
    client = bigquery.Client(project=settings.PROJECT_ID)
    table_id = f"{settings.PROJECT_ID}.{settings.BQ_DATASET}.{table}"
    errors = client.insert_rows_json(table_id, rows)
    if errors:
        raise RuntimeError(f"BigQuery errors: {errors}")
