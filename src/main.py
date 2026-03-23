import os
import argparse
from src.services.compare_service import compare_versions
from src.services.impact_service import check_impact
from src.db_manager import (
    initialize_database,
    get_connection,
    get_latest_version
)
from src.metadata_extractor import extract_metadata
from config import DATA_FOLDER


# ---------------------------------
# Fetch Previous Schema
# ---------------------------------
def get_previous_schema(dataset_name, version):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT column_name, data_type
        FROM data_dictionary
        WHERE dataset_name = ? AND version = ?
    """, (dataset_name, version))

    rows = cursor.fetchall()
    conn.close()

    return {row[0]: row[1] for row in rows}


# ---------------------------------
# Fetch Latest Dataset Hash
# ---------------------------------
def get_latest_hash(dataset_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT dataset_hash FROM datasets
        WHERE dataset_name = ?
        ORDER BY version DESC
        LIMIT 1
    """, (dataset_name,))

    row = cursor.fetchone()
    conn.close()

    return row[0] if row else None


# ---------------------------------
# Log Schema Changes
# ---------------------------------
def log_change(dataset_name, old_version, new_version,
               change_type, column_name, old_value, new_value):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO change_log
        (dataset_name, old_version, new_version,
         change_type, column_name, old_value, new_value)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        dataset_name,
        old_version,
        new_version,
        change_type,
        column_name,
        old_value,
        new_value
    ))

    conn.commit()
    conn.close()


# ---------------------------------
# Save Dataset Version
# ---------------------------------
def save_dataset_version(dataset_name, version, dataset_hash):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO datasets (dataset_name, version, dataset_hash)
        VALUES (?, ?, ?)
    """, (dataset_name, version, dataset_hash))

    conn.commit()
    conn.close()


# ---------------------------------
# Save Metadata
# ---------------------------------
def save_metadata(dataset_name, version, metadata):
    conn = get_connection()
    cursor = conn.cursor()

    for column in metadata:
        cursor.execute("""
            INSERT INTO data_dictionary
            (dataset_name, version, column_name, data_type,
             null_percentage, unique_count,
             sample_values, detected_category)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            dataset_name,
            version,
            column["column_name"],
            column["data_type"],
            column["null_percentage"],
            column["unique_count"],
            column["sample_values"],
            column["detected_category"]
        ))

    conn.commit()
    conn.close()


# ---------------------------------
# Detect Schema Changes
# ---------------------------------
def detect_changes(dataset_name, old_version, new_version, new_metadata):

    old_schema = get_previous_schema(dataset_name, old_version)
    new_schema = {
        col["column_name"]: col["data_type"]
        for col in new_metadata
    }

    changes = []
    changed_columns = []

    # Column Added
    for col in new_schema:
        if col not in old_schema:
            log_change(dataset_name, old_version, new_version,
                       "COLUMN_ADDED", col, None, new_schema[col])
            changes.append(f"+ {col} (COLUMN_ADDED)")
            changed_columns.append(col)

    # Column Removed
    for col in old_schema:
        if col not in new_schema:
            log_change(dataset_name, old_version, new_version,
                       "COLUMN_REMOVED", col, old_schema[col], None)
            changes.append(f"- {col} (COLUMN_REMOVED)")
            changed_columns.append(col)

    # Type Changed
    for col in new_schema:
        if col in old_schema and old_schema[col] != new_schema[col]:
            log_change(dataset_name, old_version, new_version,
                       "TYPE_CHANGED", col,
                       old_schema[col], new_schema[col])
            changes.append(f"~ {col} (TYPE_CHANGED)")
            changed_columns.append(col)

    if changes:
        print(f"\n🚨 Schema Changes in {dataset_name}")
        print(f"Version {old_version} → Version {new_version}")
        for change in changes:
            print(change)

        # 🔥 Trigger Impact Engine
        heatmap_df, severity_score = check_impact(changed_columns)

        if heatmap_df is not None:
            print("\n🔥 Impact Severity:", severity_score, "/ 100")

    else:
        print(f"\nNo schema changes detected for {dataset_name}.")


# ---------------------------------
# Main Execution (NOW DYNAMIC)
# ---------------------------------
def main(dataset_name=None):

    initialize_database()

    # 🔥 If dataset_name provided → process only that file
    if dataset_name:
        files_to_process = [dataset_name]
    else:
        # If no dataset specified → process all CSV files
        files_to_process = [
            f for f in os.listdir(DATA_FOLDER)
            if f.endswith(".csv")
        ]

    for file_name in files_to_process:

        file_path = os.path.join(DATA_FOLDER, file_name)

        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_name}")
            continue

        print(f"\n🔄 Processing: {file_name}")

        metadata, dataset_hash = extract_metadata(file_path)

        previous_hash = get_latest_hash(file_name)

        if previous_hash and previous_hash != dataset_hash:
            print("⚠ Content-level change detected")

        latest_version = get_latest_version(file_name)
        new_version = latest_version + 1

        if latest_version > 0:
            detect_changes(
                file_name,
                latest_version,
                new_version,
                metadata
            )

        save_dataset_version(file_name, new_version, dataset_hash)
        save_metadata(file_name, new_version, metadata)

        print(f"✅ {file_name} → Version {new_version} processed successfully!")


# ---------------------------------
# CLI ENTRY POINT
# ---------------------------------
if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Data Dictionary & Metadata Governance System"
    )

    parser.add_argument(
        "--dataset",
        type=str,
        help="Dataset name to process"
    )

    parser.add_argument(
        "--compare",
        nargs=2,
        metavar=("VERSION1", "VERSION2"),
        help="Compare two versions of a dataset"
    )

    args = parser.parse_args()

    if args.compare:

        if not args.dataset:
            print("❌ Please provide --dataset for comparison")
        else:
            version1 = int(args.compare[0])
            version2 = int(args.compare[1])

            compare_versions(
                args.dataset,
                version1,
                version2
            )

    else:
        main(dataset_name=args.dataset)