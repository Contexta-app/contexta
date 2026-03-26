#!/bin/bash

# LocalStack S3 Initialization Script
# This script runs when LocalStack is ready and creates the initial S3 bucket

set -e

echo "==========================================";
echo "Initializing LocalStack S3...";
echo "==========================================";

# Default bucket name (can be overridden by environment variable)
BUCKET_NAME=${S3_BUCKET_NAME:-contexta-documents}
AWS_REGION=${AWS_REGION:-us-east-1}

# Wait for LocalStack to be fully ready
sleep 2

# Create S3 bucket
echo "Creating S3 bucket: ${BUCKET_NAME}"
awslocal s3 mb s3://${BUCKET_NAME} --region ${AWS_REGION} || echo "Bucket already exists"

# Enable versioning (optional, good for production-like setup)
echo "Enabling versioning on bucket: ${BUCKET_NAME}"
awslocal s3api put-bucket-versioning \
  --bucket ${BUCKET_NAME} \
  --versioning-configuration Status=Enabled

# Set CORS configuration to allow frontend access
echo "Setting CORS configuration for bucket: ${BUCKET_NAME}"
awslocal s3api put-bucket-cors \
  --bucket ${BUCKET_NAME} \
  --cors-configuration '{
    "CORSRules": [
      {
        "AllowedOrigins": ["*"],
        "AllowedMethods": ["GET", "PUT", "POST", "DELETE"],
        "AllowedHeaders": ["*"],
        "ExposeHeaders": ["ETag"]
      }
    ]
  }'

# List buckets to verify
echo "==========================================";
echo "S3 Buckets:"
awslocal s3 ls

echo "==========================================";
echo "LocalStack S3 initialization complete!";
echo "Bucket: ${BUCKET_NAME}";
echo "Endpoint: http://localhost:4566";
echo "==========================================";
