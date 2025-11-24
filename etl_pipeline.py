import pandas as pd
import boto3
import os
from datetime import datetime

def run_etl(local_file='data.csv', bucket_name='your-bucket-name'):
    # Read
    df = pd.read_csv(local_file)
    # Clean
    df = df.dropna()
    df['date'] = pd.to_datetime(df['date'])
    # Transform - add year/month for partition
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    # Save local cleaned file
    out_file = 'cleaned_output.csv'
    df.to_csv(out_file, index=False)
    # Upload to S3 (if credentials configured)
    s3 = boto3.client('s3')
    key = f"cleaned/year={df['year'].min()}/month={df['month'].min()}/{out_file}"
    try:
        s3.upload_file(out_file, bucket_name, key)
        print('Upload complete to', key)
    except Exception as e:
        print('Upload skipped (no AWS configured).', str(e))

if __name__ == '__main__':
    run_etl()
