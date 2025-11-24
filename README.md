# ETL Pipeline (Python + AWS)

This repository contains a simple ETL script that reads a CSV, performs cleaning and transformation, and (optionally) uploads the cleaned file to AWS S3.

Files:
- `data.csv` — sample input data
- `etl_pipeline.py` — main script (uses boto3 for AWS upload)
- `pipeline_diagram.png` — visual flowchart of ETL steps

How to run:
1. Install dependencies: `pip install pandas boto3`
2. Configure AWS credentials (if uploading to S3)
3. Run: `python etl_pipeline.py`
