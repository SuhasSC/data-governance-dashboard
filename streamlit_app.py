import streamlit as st
import pandas as pd
import os

from src.db_manager import get_connection
from src.main import main
from src.services.compare_service import compare_versions

st.set_page_config(page_title="Data Governance Portal", layout="wide")

st.title("📊 Data Dictionary & Governance Dashboard")

# -----------------------------------------
# 🔥 FETCH DATASETS FOR SIDEBAR SELECTOR
# -----------------------------------------
# -----------------------------
# Sidebar Dataset Selector
# -----------------------------
conn = get_connection()
dataset_df = pd.read_sql_query(
    "SELECT DISTINCT dataset_name FROM datasets",
    conn
)
conn.close()

dataset_list = dataset_df["dataset_name"].tolist()

if dataset_list:
    selected_dataset = st.sidebar.selectbox(
        "Select Dataset",
        dataset_list,
        key="selected_dataset"   # 🔥 THIS FIXES IT
    )
else:
    st.sidebar.warning("No datasets available.")

# -----------------------------
# Upload & Process Page
# -----------------------------
# -----------------------------
# Sidebar Navigation
# -----------------------------
menu = st.sidebar.radio(
    "Navigation",
    ["Upload & Process", "Version History", "Compare Versions", "Impact Report"]
)

if menu == "Upload & Process":
    st.header("Upload Dataset")

    uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

    if uploaded_file:
        save_path = os.path.join("data", uploaded_file.name)

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success(f"File '{uploaded_file.name}' uploaded successfully!")

        if st.button("Process Dataset"):
            # 🔥 Process ONLY this uploaded file
            main(dataset_name=uploaded_file.name)
            st.success(f"{uploaded_file.name} processed successfully!")
# -----------------------------
# Version History Page
# -----------------------------
elif menu == "Version History":
    st.header("Dataset Version History")

    conn = get_connection()

    # 🔥 Get available datasets
    datasets_df = pd.read_sql_query(
        "SELECT DISTINCT dataset_name FROM datasets",
        conn
    )

    if datasets_df.empty:
        st.warning("No datasets processed yet.")
        conn.close()
    else:
        dataset_list = datasets_df["dataset_name"].tolist()

        selected_dataset = st.selectbox(
            "Select Dataset",
            dataset_list
        )

        version_df = pd.read_sql_query(
            """
            SELECT dataset_name, version
            FROM datasets
            WHERE dataset_name = ?
            ORDER BY version DESC
            """,
            conn,
            params=(selected_dataset,)
        )

        st.subheader(f"Version History: {selected_dataset}")
        st.dataframe(version_df, use_container_width=True)

        conn.close()

# -----------------------------
# Compare Versions Page
# -----------------------------
elif menu == "Compare Versions":
    st.header("Compare Dataset Versions")

    conn = get_connection()

    # 🔥 Get datasets dynamically
    datasets_df = pd.read_sql_query(
        "SELECT DISTINCT dataset_name FROM datasets",
        conn
    )

    if datasets_df.empty:
        st.warning("No datasets available for comparison.")
        conn.close()
    else:
        dataset_list = datasets_df["dataset_name"].tolist()

        selected_dataset = st.selectbox(
            "Select Dataset",
            dataset_list
        )

        # 🔥 Get available versions for selected dataset
        versions_df = pd.read_sql_query(
            """
            SELECT version FROM datasets
            WHERE dataset_name = ?
            ORDER BY version DESC
            """,
            conn,
            params=(selected_dataset,)
        )

        version_list = versions_df["version"].tolist()
        conn.close()

        if len(version_list) < 2:
            st.warning("Need at least 2 versions to compare.")
        else:
            col1, col2 = st.columns(2)

            with col1:
                v1 = st.selectbox("Version 1", version_list)

            with col2:
                v2 = st.selectbox("Version 2", version_list)

            if st.button("Compare"):
                changes, summary, schema1, schema2 = compare_versions(
                    selected_dataset, v1, v2
                )

                st.subheader(
                    f"Comparison: {selected_dataset} (V{v1} → V{v2})"
                )

                # Summary Metrics
                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Columns Added", summary["added"])
                m2.metric("Columns Removed", summary["removed"])
                m3.metric("Type Changes", summary["type_changed"])
                m4.metric("Total Changes", summary["total_changes"])

                st.divider()

                # Side-by-side schema
                st.subheader("Schema Comparison")

                df1 = pd.DataFrame(schema1.items(),
                                   columns=["Column", "Type"])

                df2 = pd.DataFrame(schema2.items(),
                                   columns=["Column", "Type"])

                colA, colB = st.columns(2)

                with colA:
                    st.write(f"Version {v1}")
                    st.dataframe(df1, use_container_width=True)

                with colB:
                    st.write(f"Version {v2}")
                    st.dataframe(df2, use_container_width=True)

                if changes:
                    st.subheader("Detailed Changes")
                    df_changes = pd.DataFrame(changes)
                    st.dataframe(df_changes, use_container_width=True)
                else:
                    st.success("No differences found.")

# -----------------------------
# Impact Report Page
# -----------------------------
elif menu == "Impact Report":
    st.markdown("""
---
<div style='text-align: center; font-size: 13px; opacity: 0.6;'>
    © @ M V K | Data Governance & Metadata Intelligence System
</div>
""", unsafe_allow_html=True)
    st.header("Schema Change Log & Impact")

    selected_dataset = st.session_state.get("selected_dataset")

    if not selected_dataset:
        st.warning("Please select a dataset from sidebar.")
        st.stop()

    conn = get_connection()

    # 🔥 FILTER BY DATASET
    change_log_df = pd.read_sql_query(
        """
        SELECT * FROM change_log
        WHERE dataset_name = ?
        ORDER BY id DESC
        """,
        conn,
        params=(selected_dataset,)
    )

    dependency_df = pd.read_sql_query(
        "SELECT * FROM dashboard_dependencies",
        conn
    )

    conn.close()

    st.subheader(f"Change Log: {selected_dataset}")
    st.dataframe(change_log_df, use_container_width=True)