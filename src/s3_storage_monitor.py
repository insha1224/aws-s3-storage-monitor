#!/usr/bin/env python3
"""Read object metadata from an S3 bucket and export a CSV report."""

import argparse
import csv
from pathlib import Path
from typing import Dict, List

import boto3
from botocore.exceptions import BotoCoreError, ClientError


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a CSV report of objects in an Amazon S3 bucket."
    )
    parser.add_argument("--bucket", required=True, help="Name of the S3 bucket.")
    parser.add_argument(
        "--region",
        default=None,
        help="AWS region, for example ap-south-1. Uses your AWS configuration if omitted.",
    )
    parser.add_argument(
        "--output",
        default="reports/storage_report.csv",
        help="CSV output path (default: reports/storage_report.csv).",
    )
    return parser.parse_args()


def collect_objects(bucket: str, region: str = None) -> List[Dict[str, object]]:
    """Return object metadata. This function does not modify the bucket."""
    session = boto3.Session(region_name=region)
    s3 = session.client("s3")
    paginator = s3.get_paginator("list_objects_v2")

    rows: List[Dict[str, object]] = []
    for page in paginator.paginate(Bucket=bucket):
        for item in page.get("Contents", []):
            rows.append(
                {
                    "key": item["Key"],
                    "size_bytes": item["Size"],
                    "last_modified": item["LastModified"].isoformat(),
                    "storage_class": item.get("StorageClass", "STANDARD"),
                }
            )
    return rows


def write_csv(rows: List[Dict[str, object]], output_path: str) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = ["key", "size_bytes", "last_modified", "storage_class"]
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return path


def main() -> int:
    args = parse_args()
    try:
        rows = collect_objects(args.bucket, args.region)
        report_path = write_csv(rows, args.output)
    except (BotoCoreError, ClientError) as error:
        print(f"AWS error: {error}")
        return 1
    except OSError as error:
        print(f"File error: {error}")
        return 1

    total_bytes = sum(int(row["size_bytes"]) for row in rows)
    total_mb = total_bytes / (1024 * 1024)

    print(f"Bucket: {args.bucket}")
    print(f"Objects scanned: {len(rows)}")
    print(f"Total size: {total_mb:.2f} MB ({total_bytes} bytes)")
    print(f"CSV report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
