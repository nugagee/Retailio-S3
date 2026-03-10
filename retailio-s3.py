import os 
import boto3 
import pandas as pd
import awswrangler as wr
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Getting the keys from the .env file
access = os.getenv('ACCESS_KEY')
secret = os.getenv('SECRET_KEY')
region = os.getenv('REGION')

bucket = "retailio-data-lake-amdari-wale"

# Creating a boto3 session: AWS sdk for python
session = boto3.Session(
    aws_access_key_id = access,
    aws_secret_access_key = secret,
    region_name = region
)

datasets = {
    "sales": "data/sales.csv",
    "products": "data/products.csv",
    "customers": "data/customers.csv"
}

for name, path in datasets.items():
    if os.path.exists(path):
        df = pd.read_csv(path, encoding='latin1')
        wr.s3.to_parquet(
            df=df,
            path=f"s3://{bucket}/raw/{name}.parquet",
            boto3_session=session,
            index=False,
            mode='overwrite',
            dataset=True
        )
        print(f"Uploaded {name} dataset to S3 as Raw Parquet.")
    else:
        print(f"File {path} does not exist. Skipping {name} dataset.")