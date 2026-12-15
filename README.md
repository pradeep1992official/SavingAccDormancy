# Savings Account Dormancy and Customer Churn Prediction

This project estimates 90-day churn risk for savings account customers. It compares Logistic Regression, Random Forest, and Extra Trees on a dataset of 100,000 records with 5% observed churn. The modeling target is `churn_90d`.

## Files

| File | Purpose |
|---|---|
| [Project brief](FinTech_Churn_Project_Brief.md) | Scope and deliverables |
| [Data inspection notebook](src/01_data_inspection.ipynb) | Data cleaning, exploration, and cleaned CSV export |
| [Modeling notebook](src/02_churn_modeling.ipynb) | Model training, evaluation, threshold selection, and exports |
| [MySQL schema](sql/schema.sql) | Database and table setup, plus verification queries |
| [Streamlit app](app.py) | Observed churn charts, ranked risk report, CSV download, and single-customer prediction |
| [Project report](docs/Churn_Project_Report.docx) | Methodology, results, and limitations |
| [Presentation](docs/Churn_Project_Presentation_Redesigned.pptx) | Project walkthrough and findings |

## Layout

The notebooks in `src/` contain the current cleaning, EDA, training, and evaluation code. `data/` holds the source and cleaned CSVs, `sql/` holds the schema, `artifacts/` holds the fitted model bundle, and `outputs/` holds the ranked test report. The report and presentation are in `docs/`. The optional settings in `.env.example` can be exported as environment variables before starting Streamlit. The app prompts for the password.

## Run locally

Use Python 3.14 and MySQL Community Server 8.4. Run the notebooks and Streamlit with the same Python environment so the saved scikit-learn model loads with the training version.

### 1. Install dependencies and prepare the data

From the project folder:

```powershell
python -m pip install -r requirements.txt
python -m notebook
```

If you use Anaconda on Windows, replace `python` in these commands with `& "$env:USERPROFILE\anaconda3\python.exe"`.

Place the authorized source CSV, `data/fintech_savings_dormancy.csv`, under the project's data folder. Run `src/01_data_inspection.ipynb` to generate `data/fintech_savings_cleaned.csv`.

### 2. Create and populate MySQL

Run `sql/schema.sql` in your MySQL editor. The count query will show an empty table on a fresh setup. Run the import once on the empty table.

```sql
SELECT @@secure_file_priv AS import_folder;
```

Copy `data/fintech_savings_cleaned.csv` into the permitted folder returned by MySQL. Replace the example path below with the copied file's full path.

```sql
LOAD DATA INFILE 'C:/your-allowed-folder/fintech_savings_cleaned.csv'
INTO TABLE fintech_churn.savings_customers
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 LINES;
```

The command assumes Windows line endings, as in the project's current CSV. Run the final verification query in `sql/schema.sql` after the import. Expected results are 100,000 rows, 100,000 unique customers, 5,000 churners, and 5.00% churn.

### 3. Train and export the model

Run `src/02_churn_modeling.ipynb` from top to bottom. It reads the cleaned CSV and produces `artifacts/churn_model.joblib` and `outputs/customer_churn_risk_test.csv`. The saved model bundle contains the fitted estimator, scaler, feature columns, and risk cutoffs.

### 4. Start Streamlit

```powershell
python -m streamlit run app.py
```

Enter your local MySQL password and select **Load dashboard**. The app connects to `127.0.0.1:3306` as `root` for the local demo. The risk report and prediction form use the notebook exports.

The project uses a public dataset. Keep MySQL credentials outside the repository and include the dataset source and applicable license when sharing the data.

For an existing database loaded from the early export, run `sql/sync_corrected_ages.sql` to apply the age correction and verify the counts.

## Results

Logistic Regression had the highest baseline PR-AUC (0.1813), followed by Random Forest (0.1563) and Extra Trees (0.1368). At the validation-selected cutoff of 0.15, Logistic Regression flagged 864 of 20,000 test customers and identified 214 of 1,000 actual churners, giving 24.77% precision and 21.4% recall. This supports targeted outreach with limited coverage. The test report illustrates risk prioritization, and a campaign pilot would measure retention impact.

