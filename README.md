# AWS S3 Storage Monitor (Python)

A beginner-friendly Python project that reads object information from an Amazon S3 bucket and creates a CSV storage report.

## Features
- Connects to AWS using the standard AWS credential chain (no credentials stored in source code).
- Lists objects in a bucket.
- Calculates total object count and total size.
- Exports object details to a CSV report.

## Technology
- Python 3.9+
- boto3 (AWS SDK for Python)
- Amazon S3

## Project structure
```text
aws-s3-storage-monitor/
├── src/
│   └── s3_storage_monitor.py
├── reports/
│   └── .gitkeep
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. Install Python 3.9 or later.
2. Download this repository and open its folder in a terminal.
3. Create and activate a virtual environment (recommended):
   - Windows: `py -m venv .venv` then `.venv\Scripts\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## AWS access

This script uses boto3's standard credential chain. Configure credentials securely using an AWS profile or an approved environment/role-based method. Do not paste access keys into the Python file or commit credentials to GitHub.

The AWS identity needs permission to list objects in the selected bucket, such as `s3:ListBucket`. No upload, delete, or modification permission is required.

## Run

```bash
python src/s3_storage_monitor.py --bucket YOUR_BUCKET_NAME --region ap-south-1
```

Optional CSV output path:

```bash
python src/s3_storage_monitor.py --bucket YOUR_BUCKET_NAME --region ap-south-1 --output reports/storage_report.csv
```

The script only reads object metadata and writes a local CSV file. It does not change or delete anything in S3.

## Example output

```text
Bucket: example-bucket
Objects scanned: 3
Total size: 1.25 MB
CSV report: reports/storage_report.csv
```

The example above is illustrative; your results will depend on your bucket.

## Cost and safety
- S3 requests and other AWS services may incur charges depending on your account, region, and usage. Check current AWS pricing.
- Use a test bucket and only buckets you are authorized to access.
- Keep AWS credentials out of source code, screenshots, and GitHub.
- This project has not been deployed or tested against your AWS account. Verify it in your own environment.

## Learning outcomes
- Python command-line arguments
- Working with AWS SDK (`boto3`)
- S3 pagination
- File handling and CSV export
- Basic cloud permissions and secure credential handling

## Author
Insha Shaikh
