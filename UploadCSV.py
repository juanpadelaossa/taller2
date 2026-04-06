import boto3

# Crear cliente S3
s3 = boto3.client('s3')

# Variables
bucket_name = 'datalake-bronze-444655873165'
file_path = 'extorsion.csv'
s3_key = 'taller/extorsion.csv'  # ✅ correcto

# Subir archivo
s3.upload_file(file_path, bucket_name, s3_key)

print("Archivo subido correctamente")