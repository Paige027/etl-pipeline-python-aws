# ETL Pipeline (Python + AWS)

A simple end-to-end ETL pipeline that ingests raw files, cleans and transforms the data, and loads outputs into AWS S3.

## 🎯 Objectives

- Build a basic, reusable Python ETL workflow.  
- Demonstrate ingest–transform–load steps clearly.  
- Use AWS S3 as the storage layer for processed data.

## 🔄 ETL Flow

1. **Extract**  
   - Read raw CSV/JSON files from a local `input/` folder (or another source).

2. **Transform**  
   - Clean column names and data types  
   - Handle missing values and duplicates  
   - Apply simple business rules (e.g. filter invalid rows)

3. **Load**  
   - Write the cleaned data to `output/`  
   - Upload processed files to an **AWS S3** bucket

## 🛠️ Tools & Libraries

- Python  
- `pandas` for data manipulation  
- `boto3` for AWS S3 interaction  
- `os` / `pathlib` for file handling  

## 📁 Project Structure

- `src/`
  - `extract.py` – functions for reading raw data  
  - `transform.py` – data cleaning and transformation logic  
  - `load.py` – upload to S3  
  - `main.py` – orchestrates the ETL steps
- `config/`
  - configuration for paths, bucket names, etc. (e.g. `config.yaml`)
- `input/` – raw data (ignored in `.gitignore` if large)  
- `output/` – processed data  
- `README.md` – this file  

*(You can adapt the structure to match your actual repo.)*

## 🚀 How to Run (Example)

1. Set your AWS credentials (e.g. via `aws configure` or environment variables).  
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
