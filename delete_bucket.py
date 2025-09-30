import boto3

s3 = boto3.client('s3')
bucket_name = 'my-boto3-s3-bucket-srikavya'   # replace with your actual bucket name

# Empty bucket (delete all objects and versions first)
paginator = s3.get_paginator('list_object_versions')
for page in paginator.paginate(Bucket=bucket_name):
    if 'Versions' in page:
        for version in page['Versions']:
            s3.delete_object(Bucket=bucket_name, Key=version['Key'], VersionId=version['VersionId'])
    if 'DeleteMarkers' in page:
        for marker in page['DeleteMarkers']:
            s3.delete_object(Bucket=bucket_name, Key=marker['Key'], VersionId=marker['VersionId'])

# Now delete the bucket
s3.delete_bucket(Bucket=bucket_name)
print(f'Bucket {bucket_name} deleted successfully!')
