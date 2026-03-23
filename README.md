# 📊 Data Dictionary & Governance Dashboard

A **full-stack Data Governance & Metadata Management System** built using **Streamlit, Python, and SQLite**.
This project helps track dataset changes, manage schema evolution, and analyze the **impact of data changes on business dashboards**.

---

## 🚀 Project Overview

In real-world data systems, datasets keep changing — columns get added, removed, or modified.
This project solves that problem by:

* 📌 Tracking dataset versions
* 📌 Maintaining a **data dictionary**
* 📌 Detecting schema changes automatically
* 📌 Logging all changes
* 📌 Analyzing **impact on dashboards**
* 📌 Visualizing impact using **heatmaps**

---

## 🧠 Key Features

### 🔹 1. Dataset Upload & Processing

* Upload CSV datasets
* Automatically extract metadata:

  * Column names
  * Data types
  * Null %
  * Unique values
* Store metadata in database

---

### 🔹 2. Version Control System

* Each dataset upload creates a **new version**
* Tracks:

  * Dataset name
  * Version number
  * Dataset hash (for change detection)

---

### 🔹 3. Schema Change Detection

Detects:

* ✅ Column Added
* ❌ Column Removed
* 🔄 Data Type Changed

---

### 🔹 4. Change Log Tracking

Stores all changes with:

* Old version → New version
* Column affected
* Type of change
* Timestamp

---

### 🔹 5. Compare Versions (Dynamic)

Compare any two versions:

* Side-by-side schema comparison
* Metrics:

  * Columns added
  * Removed
  * Type changed
* Detailed change breakdown

---

### 🔹 6. Impact Analysis Engine 🔥

When schema changes happen:

* Detects **affected dashboards**
* Maps columns → dashboards
* Calculates **impact severity score**

---

### 🔹 7. Impact Heatmap Visualization 📊

Visual representation of:

* Which dashboards are affected
* Which columns caused impact
* Intensity of impact (color-based)

---

## 🏗️ Project Architecture

```
User (Streamlit UI)
        ↓
Upload CSV Dataset
        ↓
Metadata Extractor
        ↓
Database (SQLite)
        ↓
Schema Change Detection
        ↓
Change Log Storage
        ↓
Impact Engine
        ↓
Dashboard Dependencies Mapping
        ↓
Heatmap Visualization (UI)
```

---

## ⚙️ Tech Stack

| Layer         | Technology              |
| ------------- | ----------------------- |
| Frontend      | Streamlit               |
| Backend       | Python                  |
| Database      | SQLite                  |
| Data          | Pandas                  |
| Visualization | Plotly / Pandas Styling |

---

## 📁 Project Structure

```
Data_Dictionary_Generator/
│
├── streamlit_app.py
├── config.py
├── requirements.txt
├── README.md
│
├── data/
│   └── *.csv
│
├── database/
│   └── schema.sql
│
├── src/
│   ├── main.py
│   ├── db_manager.py
│   ├── metadata_extractor.py
│   │
│   └── services/
│       ├── compare_service.py
│       ├── impact_service.py
```

---

## ▶️ How to Run

### 1️⃣ Clone Repository

```bash
git clone https://github.com/SuhasSC/data-governance-dashboard.git
cd data-governance-dashboard
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run Application

```bash
streamlit run streamlit_app.py
```

---

## 📊 Real-Time Example

### Scenario:

HR dataset gets updated

#### Version 1:

```
id, name, salary
```

#### Version 2:

```
id, name, salary, department
```

### System detects:

* ➕ Column Added → `department`

### Impact:

* HR Dashboard affected
* Severity Score: Medium

### Heatmap:

| Dashboard    | department |
| ------------ | ---------- |
| HR Dashboard | 🔴 High    |

---

## 📈 Use Cases

* Data Governance Teams
* Data Engineering Pipelines
* BI Dashboard Monitoring
* Schema Evolution Tracking
* Impact Analysis before deployment

---

## 💡 Future Enhancements

* 🔐 User Authentication
* ☁️ Cloud Deployment (AWS / GCP)
* 📊 Advanced Visual Analytics
* 🤖 AI-based Impact Prediction
* 🔔 Alerts for schema changes

---

## 👨‍💻 Author

**Suhas S Chauhan**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share!