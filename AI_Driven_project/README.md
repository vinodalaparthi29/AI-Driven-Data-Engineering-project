# AI-Driven Data Cleaning Recommendation Engine

**B.Tech Project — KL University, Dept. of CSE, 2025–2026**  
Team: Y. Shane · A. Vinod · KVSV. Manitej | Guide: Velthuru Vinisha

---

## Folder Structure

```
ai_data_cleaner/
├── main.py                          ← Entry point — run this
├── config.py                        ← All thresholds and weights
├── requirements.txt
├── data/
│   └── sample_input.csv             ← Dirty sample dataset
├── outputs/
│   └── recommendations.json         ← Generated after running
├── src/
│   ├── data_loader.py               ← Stage 1: Ingestion
│   ├── profiler.py                  ← Stage 2: Profiling
│   ├── recommender.py               ← Stage 4: Recommendations
│   ├── reporter.py                  ← Stage 5: DQS + Output
│   └── detectors/
│       ├── missing_detector.py
│       ├── outlier_detector.py      ← IQR + Isolation Forest
│       ├── type_detector.py
│       ├── duplicate_detector.py
│       ├── skew_detector.py
│       └── encoding_detector.py
├── airflow_dags/
│   └── cleaning_pipeline_dag.py    ← Airflow DAG (optional)
└── index.html                       ← Project website (open in browser)
```

---

## Quick Start in VS Code

### 1. Open the project folder
```
File → Open Folder → select ai_data_cleaner/
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the engine on the sample dataset
```bash
python main.py --input data/sample_input.csv
```

### 5. Run on your own CSV
```bash
python main.py --input path/to/your_data.csv --output outputs/my_report.json
```

---

## Output

The engine prints a colour-coded CLI report and saves a structured JSON to `outputs/recommendations.json`.

**Example terminal output:**
```
[HIGH]   employee_id → DROP 2 exact duplicate rows
[HIGH]   age         → IMPUTE with median (15.2% missing)
[HIGH]   salary      → STRIP currency symbols, cast to float
[MEDIUM] hire_date   → Standardize to ISO 8601 format
[LOW]    is_remote   → Map yes/no to boolean dtype

Data Quality Score (DQS): 62 / 100 [NEEDS ATTENTION]
```

---

## Apache Airflow (Optional — Production Scheduling)

```bash
pip install apache-airflow
export AIRFLOW_HOME=~/airflow
airflow db init
airflow standalone
```
Then copy `airflow_dags/cleaning_pipeline_dag.py` into `~/airflow/dags/`.  
Open http://localhost:8080 in your browser to see the DAG.

---

## Adjusting Thresholds

All detection thresholds and DQS weights are in `config.py`.  
Edit them there — no changes needed anywhere else.
