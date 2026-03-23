from src.db_manager import get_connection


def normalize_dtype(dtype):
    """Normalize dtype for consistent comparison."""
    if dtype is None:
        return None

    dtype = str(dtype).lower()

    if "int" in dtype:
        return "int"
    if "float" in dtype:
        return "float"
    if "datetime" in dtype or "date" in dtype:
        return "datetime"
    if "bool" in dtype:
        return "bool"

    return "string"


def get_schema_by_version(dataset_name, version):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT column_name, data_type
        FROM data_dictionary
        WHERE dataset_name = ? AND version = ?
    """, (dataset_name, version))

    rows = cursor.fetchall()
    conn.close()

    schema = {}

    for col, dtype in rows:
        # Ignore accidental CSV blank columns
        if col.startswith("Unnamed"):
            continue

        schema[col] = normalize_dtype(dtype)

    return schema


def compare_versions(dataset_name, version1, version2):
    schema1 = get_schema_by_version(dataset_name, version1)
    schema2 = get_schema_by_version(dataset_name, version2)

    changes = []

    added = []
    removed = []
    type_changed = []

    # Added
    for col in schema2:
        if col not in schema1:
            added.append(col)

    # Removed
    for col in schema1:
        if col not in schema2:
            removed.append(col)

    # Type changed
    for col in schema1:
        if col in schema2 and schema1[col] != schema2[col]:
            type_changed.append(col)

    for col in added:
        changes.append({"column": col, "change_type": "COLUMN_ADDED"})

    for col in removed:
        changes.append({"column": col, "change_type": "COLUMN_REMOVED"})

    for col in type_changed:
        changes.append({"column": col, "change_type": "TYPE_CHANGED"})

    summary = {
        "added": len(added),
        "removed": len(removed),
        "type_changed": len(type_changed),
        "total_changes": len(changes)
    }

    return changes, summary, schema1, schema2