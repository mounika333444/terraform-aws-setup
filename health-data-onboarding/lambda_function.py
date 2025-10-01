import boto3
import csv
import json
# import boto3

# s3 = boto3.client("s3")
# bucket = "myawsbucket333444"
# local_file = "output.csv"
# s3_key = "output/output.csv"  # optional folder in bucket

# s3.upload_file(local_file, bucket, s3_key)

# print(f"✅ File uploaded to s3://{bucket}/{s3_key}")


s3 = boto3.client("s3")
bucket = "myawsbucket333444"
local_file = "output.csv"
s3_key = "output/output.csv"  # optional folder in bucket

s3.upload_file(local_file, bucket, s3_key)

print(f" File uploaded to s3://{bucket}/{s3_key}")


def lambda_handler(event, context):
    bucket = "myawsbucket333444"
    key = "prior_auth_requests.csv"  # your CSV file in S3

    s3 = boto3.client("s3")
    response = s3.get_object(Bucket=bucket, Key=key)

    content = response['Body'].read().decode('utf-8').splitlines()
    csv_reader = csv.DictReader(content)

    rows = [row for row in csv_reader]

    return {
        "statusCode": 200,
        "body": json.dumps(rows)
    }
