from src.db_manager import get_connection


def seed_sample_dependencies():
    conn = get_connection()
    cursor = conn.cursor()

    sample_data = [
        ("HR_Dashboard", "salary"),
        ("HR_Dashboard", "department"),
        ("Sales_Report", "salary"),
        ("Finance_Report", "experience"),
    ]

    cursor.executemany("""
        INSERT INTO dashboard_dependencies (dashboard_name, column_name)
        VALUES (?, ?)
    """, sample_data)

    conn.commit()
    conn.close()


from src.db_manager import get_connection
import pandas as pd


def check_impact(changed_columns):

    conn = get_connection()

    impact_data = []

    for column in changed_columns:
        query = """
            SELECT dashboard_name
            FROM dashboard_dependencies
            WHERE column_name = ?
        """

        rows = pd.read_sql_query(query, conn, params=(column,))

        for _, row in rows.iterrows():
            impact_data.append({
                "dashboard": row["dashboard_name"],
                "column": column,
                "impact": 1
            })

    conn.close()

    if not impact_data:
        return None, 0

    df = pd.DataFrame(impact_data)

    # Create heatmap matrix
    heatmap_df = df.pivot_table(
        index="dashboard",
        columns="column",
        values="impact",
        aggfunc="sum",
        fill_value=0
    )

    severity_score = min(len(heatmap_df) * 10, 100)

    return heatmap_df, severity_score