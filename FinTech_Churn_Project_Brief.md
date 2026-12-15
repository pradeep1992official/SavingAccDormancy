# FinTech Savings Account Dormancy and Customer Churn Prediction Using Machine Learning

## Project brief

**Domain** — FinTech (Financial Technology), Banking and Customer Analytics  
**Dataset** — 100,000 reported customer records and 17 documented columns  
**Primary prediction target** — `churn_90d`  
**Prediction horizon** — 90 days from the prediction date  
**Working approach** — The learner supplies project inputs and works through the implementation with step-by-step guidance, hands-on exercises, and review.

## Business problem

FinTech companies and digital banking platforms provide savings accounts for deposits, savings, and transactions. Customers may gradually reduce activity, become inactive, or discontinue using the platform. Detecting this only after disengagement can cost the business an opportunity to retain customers through personalised offers, engagement campaigns, or service improvements.

The project will use historical customer demographics, account details, transactions, savings patterns, and engagement indicators available at prediction time to estimate 90-day churn risk.

## Objectives and expected outcome

Develop a supervised binary classification model that predicts customer churn within 90 days. Use EDA and visualisations to identify at-risk customers, understand factors associated with churn, and provide actionable insights for targeted retention strategies. The business aims to reduce attrition and improve engagement. A campaign test would establish whether a proposed intervention achieves those outcomes.

The finished system will score and rank savings account customers by churn risk and support proactive retention decisions through an interactive dashboard and individual predictions.

The documented data supports the churn target. A separate account dormancy model requires an agreed dormancy definition and supporting transaction history or account status labels. App login recency measures engagement. An account may still transact while its customer has stopped logging in.

## Skills to develop

- Python for data analytics using Pandas and NumPy.
- Data cleaning and preprocessing.
- Handling missing and noisy real-world data.
- Exploratory data analysis and visualisation.
- Feature engineering for machine learning.
- Supervised machine learning classification.
- Model evaluation and performance metrics.

## Dataset feature dictionary

| Field | Type or role | Meaning |
|---|---|---|
| `customer_id` | Identifier | Unique identification number assigned to the customer. |
| `age` | Numeric | Age in years. |
| `region` | Categorical | Geographical region, such as Metro or Tier 2. |
| `employment_type` | Categorical | Employment category, such as Salaried. |
| `annual_income_inr` | Numeric | Estimated annual income in Indian rupees. |
| `account_tenure_months` | Numeric | Months the customer has maintained the savings account. |
| `app_plan` | Categorical | Subscription or service plan, such as Basic or Plus. |
| `risk_segment` | Categorical | Assigned risk category, such as Low or Medium. |
| `monthly_transactions` | Numeric | Number of transactions performed in a month. |
| `monthly_spend_inr` | Numeric | Total or representative monthly spending in Indian rupees. |
| `average_balance_inr` | Numeric | Average account balance in Indian rupees. |
| `failed_payments_6m` | Numeric | Failed payment attempts in the past six months. |
| `support_tickets_6m` | Numeric | Support tickets raised in the past six months. |
| `days_since_last_login` | Numeric | Days since the customer's most recent app login. |
| `has_savings_goal` | Binary | Customer has set a savings goal (1 = yes, 0 = no). |
| `auto_save_enabled` | Binary | Automatic savings is enabled (1 = yes, 0 = no). |
| `churn_90d` | Target | 1 = labelled as churned within 90 days. 0 = labelled as having stayed through the window. |

Retain `customer_id` for MySQL and the scoring export and exclude it from the predictors. Confirm how and when `risk_segment` was assigned before including it. Features should be available before the target window and should exclude information from that window.

## 🔍 Approach

### 1. 📥 Data Collection

- Collect the customer dataset containing 100,000 records.
- Understand the available customer, account, transaction, and engagement features.
- Identify the target variable: `churn_90d`.

### 2. 🧹 Data Cleaning and Preprocessing

- Check for missing values and duplicate records.
- Handle missing values using suitable statistical methods.
- Identify and handle invalid or inconsistent data.
- Validate data types and categorical values.
- Detect outliers using the IQR method and decide how to handle them.

### 3. 🔎 Exploratory Data Analysis (EDA)

- Analyze the overall customer churn rate.
- Study customer demographics and account characteristics.
- Analyze savings balances, transaction behavior, and engagement patterns.
- Compare churned and non-churned customers.
- Identify patterns using charts, graphs, and correlation analysis.

### 4. ⚙️ Feature Engineering

- Select relevant features for churn prediction.
- Encode categorical variables using One-Hot Encoding.
- Scale numerical features using StandardScaler where required.
- Separate the input features (X) and target variable (y).
- Check for class imbalance in the target variable.

### 5. ✂️ Train-Test Split

- Split the dataset into training and testing datasets.
- Use an 80:20 split.
- Apply stratified sampling to maintain the churn proportion in both datasets.
- Use the training data for model development and the test data for final evaluation.

### 6. 🤖 Model Development

Develop and compare multiple machine learning models:

- Logistic Regression
- Random Forest Classifier
- Extra Trees Classifier

Use suitable preprocessing pipelines to ensure consistent data transformation.

### 7. 📊 Model Evaluation

The developed machine learning models will be evaluated using Accuracy, Precision, Recall, F1-Score, ROC-AUC, and PR-AUC. Accuracy measures the overall correctness of the model's predictions, while Precision identifies how many customers predicted as churned actually churned. Recall measures how effectively the model identifies customers who actually churned. The F1-Score provides a balance between Precision and Recall. ROC-AUC evaluates the model's ability to distinguish between churn and non-churn customers, whereas PR-AUC is particularly useful for assessing model performance on the minority churn class. These metrics will help compare the models and select the most suitable model for customer churn prediction.

### 8. 🎯 Threshold Optimization

- Analyze predicted churn probabilities.
- Test different classification thresholds.
- Identify a suitable threshold based on business requirements.
- Balance customer retention opportunities against the cost of unnecessary retention campaigns.
- Use validation data for threshold selection before final test evaluation.

### 9. 🚨 Customer Churn Risk Prediction

- Generate churn probabilities for customers.
- Classify customers into risk categories such as:
  - High Risk: High probability of churn
  - Medium Risk: Moderate probability of churn
  - Low Risk: Low probability of churn
- Create a customer-level risk report.
- Export the predictions into a CSV file for further analysis.

### 10. 💡 Business Insights and Recommendations

- Identify the major factors associated with customer churn.
- Determine which customer groups need immediate attention.
- Recommend personalized retention strategies.
- Suggest customer engagement campaigns based on risk levels.
- Provide actionable insights to improve customer retention.

### 11. 🏁 Final Conclusion

- Compare the performance of all developed models.
- Select the most suitable model based on business objectives.
- Summarize the key findings from EDA and model evaluation.
- Explain how the model can support proactive customer retention in FinTech.

## Visualizations throughout the project

Include a chart wherever it helps explain a data quality issue, compare results, or support a business decision. Add it beside the relevant analysis in the notebook and reuse the key figures in the report, presentation, or Streamlit dashboard. Use a table for exact counts and values when it communicates the result more clearly.

| Project step | Visualizations to use where helpful |
|---|---|
| Data cleaning and preprocessing | Missing-value percentage bars for affected columns and box plots for reviewing IQR outliers. Use before-and-after distributions when a cleaning decision changes the data. |
| Exploratory data analysis | Overall churn bar chart, churn-rate bars by customer group, and histograms or box plots for numeric distributions. Use a heatmap for selected correlations or a two-way comparison such as login recency and transaction frequency. |
| Feature engineering and model evaluation | Class distribution bars when discussing imbalance. Use model comparison charts, confusion matrices, and ROC and precision–recall curves to explain performance. |
| Threshold optimization | Plot precision and recall across candidate thresholds using validation predictions. Show the selected threshold and the associated outreach volume where relevant. |
| Churn risk and business insights | Show the number of customers by predicted risk tier and highlight segments where retention outreach could be tested. |

Give each chart a descriptive title and label its axes and units. For churn-rate comparisons, show the group sizes in the chart or an accompanying table and use the overall churn rate as a reference where helpful. Distinguish observed churn rates from predicted churn probabilities.

## Fifteen-question EDA checklist

| # | Question | Analysis or evidence |
|---|---|---|
| 1 | What are the basic dataset characteristics? | Determine row and feature counts, the observation unit, and memory usage. |
| 2 | What is the overall structure? | Profile data types, categorical levels, numeric and binary fields, and their distributions. |
| 3 | What patterns exist? | Examine trends and relationships in account behaviour, customer characteristics, and churn. |
| 4 | Are outliers present? | Inspect IQR flags and box plots. Investigate whether extremes are genuine or erroneous. |
| 5 | What is missing? | Measure null counts and percentages and investigate possible causes. |
| 6 | How correct is the data? | Verify source provenance, check duplicates and ID uniqueness, and validate categories and labels. |
| 7 | Are variables correlated? | Use selected numeric correlations and charts to investigate relationships. |
| 8 | How does this compare with past performance? | Compare consistent metrics by period if dates and full 90-day follow-up are available. |
| 9 | Is there seasonality? | Look for recurring patterns only if the time coverage supports that analysis. |
| 10 | How variable are the features? | Compare spread, quantiles, means, medians, minima, and maxima. |
| 11 | Do observations match expectations? | Check whether ranges and combinations make sense in light of the field definitions. |
| 12 | What could explain unexpected results? | Check small groups, missingness, data definitions, timing, and underlying behaviours. |
| 13 | How do subsets differ? | Compare customer count, churn count, and churn rate by region, plan, or activity band. |
| 14 | Do features need transformation? | Identify encoding, scaling, or other transformation needs and fit learned transformations on training data. |
| 15 | What information is missing? | Track unresolved questions about data provenance, label creation, feature timing, and business definitions. |

## Final deliverables

| Deliverable | Required contents |
|---|---|
| **Python source code** | Readable scripts for EDA, preprocessing, feature engineering, model training, evaluation, and scoring, plus the fitted model pipeline and reproducible run instructions. |
| **MySQL database** | Cleaned dataset, SQL schema, and repeatable import steps. Verify loaded row and unique customer counts against the cleaned file. Use `customer_id` as the primary key only after confirming completeness and uniqueness. Store cleaned, readable features in SQL and apply fitted model transformations in Python. |
| **Streamlit application** | Deployed interactive dashboards for churn patterns, model performance, and the customer risk list. Include CSV download and a form for entering customer details to view a churn probability estimate and High, Medium, or Low risk. Use the fitted pipeline and test valid and invalid inputs and normal app operation. |
| **Customer risk CSV** | Customer identifier, churn score, and risk category, ranked for outreach. |
| **Documentation and presentation** | Detailed project report and presentation covering the problem, dataset, quality decisions, methodology, visualisations, evaluation, threshold rationale, findings, retention recommendations, conclusions, and limitations. |

### Tools by deliverable

| Deliverable | Tools you can use |
|---|---|
| Python source code | **Jupyter Notebook or Google Colab** for guided exploration, **VS Code** for maintaining scripts, **Pandas and NumPy** for profiling and cleaning, **Matplotlib and Seaborn** for EDA, **scikit-learn** for pipelines, model training, and evaluation, and **joblib** for saving the fitted pipeline. |
| MySQL database | **MySQL Community Server** to store the cleaned data, **MySQL Workbench** to create the schema and check imports with SQL queries, and **MySQL Connector/Python** to automate the load from Python. |
| Streamlit application | **Streamlit** for the dashboard, customer input form, predictions, and CSV download. Use **Plotly** for interactive charts. Run locally during development and use **Streamlit Community Cloud** with a **GitHub** repository if the data and model are cleared for that hosting environment. |
| Customer risk CSV | **Pandas** to combine customer IDs, churn scores, and risk categories and export the ranked report with `to_csv()`. Use **Excel** to review the export. |
| Documentation and presentation | **Markdown** for setup and run instructions, **Microsoft Word or Google Docs** for the detailed report, and **PowerPoint or Google Slides** for the final presentation. |

## Integrated workflow and GitHub submission

Submit **one GitHub repository URL** in the form `https://github.com/<username>/<repository>`. The root README is the entry point. Link to the project brief, implementation, report, presentation, and optional live Streamlit demo from that page. Give the evaluator repository access before submitting if the repository is private.

### How the deliverables connect

1. **Python cleaning → MySQL.** Clean the source CSV and load the customer-level table using the committed SQL schema and Python import script. Use the data dictionary to keep column names and types consistent.
2. **MySQL → EDA and training.** Python reads the cleaned table through a shared data-loading function. EDA produces the figures used in the report and dashboard. Training fits the preprocessing and classifier together and saves the selected pipeline, expected input fields, and risk cutoffs.
3. **Saved pipeline → scoring CSV and Streamlit.** Batch scoring reads eligible customer rows from MySQL and uses the saved pipeline and cutoffs to generate the downloadable risk CSV. The Streamlit form uses the same scoring function to predict from user-entered details. Dashboard views read the resulting risk report, evaluation summaries, and EDA outputs.
4. **Results → report and presentation.** Reference the figures, metrics, selected threshold, and retention findings produced by the workflow. Use repo-relative links so the evaluator can trace each result back to the code.

### Suggested repository layout

| Location | Contents |
|---|---|
| `README.md` | Project overview, setup commands, run order, screenshots, and links to each deliverable |
| `FinTech_Churn_Project_Brief.md` | Scope, dataset dictionary, workflow, and grading rubric |
| `requirements.txt` | Python dependencies for the analysis, MySQL connection, and Streamlit |
| `.env.example` and `.gitignore` | Database configuration template with placeholders and exclusions for local credentials and restricted data |
| `sql/schema.sql` | MySQL table definitions |
| `src/` | Data cleaning, MySQL import and read, EDA, training, evaluation, and shared scoring scripts |
| `app.py` | Streamlit entry point |
| `artifacts/` | Documented output location for the fitted pipeline, feature schema, and risk cutoffs |
| `outputs/` | Documented output location for metrics, figures, and the risk CSV |
| `docs/` | Detailed report and final presentation |

The README should describe this run order: install dependencies, configure MySQL, create the schema, clean and load the CSV, run EDA and training, generate the risk report, then start Streamlit with `streamlit run app.py`. Include approved sample data or documented data access so the evaluator can run the project without access to your local machine. Keep database credentials and restricted customer data, scores, and other sensitive outputs outside Git. Use approved or synthetic examples for a public demo.

**Before submission**, verify the workflow from a fresh clone. Confirm the database load, model training, CSV generation, dashboard, and individual prediction form work together. Check that preset form values and the same values submitted through batch scoring produce the same score and risk category. Open the repository URL using the evaluator's expected access and verify the README links.

## Project evaluation rubric

| Criterion | Weight | What will be assessed |
|---|---:|---|
| Data cleaning and preprocessing | 15% | Missing values, duplicates, invalid and inconsistent data, and appropriate treatment of outliers. |
| Exploratory data analysis | 15% | Analysis of demographics and account behaviour, churn patterns and trends, meaningful visualisations, and business insights. |
| Feature engineering and data preparation | 10% | Feature selection, one-hot encoding, scaling where appropriate, class imbalance, and train-test split. |
| Machine learning model development | 20% | Suitable algorithms, baseline and advanced models, comparable results, and justified model selection. |
| Model evaluation and optimisation | 15% | Accuracy, precision, recall, F1-score, ROC-AUC, PR-AUC, confusion matrix, and threshold optimisation against business needs. |
| Business insights and recommendations | 10% | High-risk customers, factors associated with churn, and actionable retention strategies. |
| Streamlit deployment | 10% | Interactive app, trained model integration, customer input form, churn probability and risk category, insights and charts, and verified operation. |
| Documentation and project presentation | 5% | Project documentation and presentation explaining the problem, methodology, results, and conclusions. |
| **Total** | **100%** | |

## First hands-on checkpoint

Inspect the raw dataset before cleaning. Share aggregate outputs for shape, data types, memory, missingness, unique values, repeated customer IDs, exact duplicates, and target counts. Check category values for `region`, `employment_type`, `app_plan`, and `risk_segment`, and verify both binary flags. Use those results to make the first cleaning decisions. The source, prediction date, churn event definition, 90-day follow-up, and availability of a separate dormancy outcome still need confirmation.

```python
import pandas as pd

df = pd.read_csv("your_dataset.csv", dtype={"customer_id": "string"})
ids = df["customer_id"]
target = df["churn_90d"]

profile = pd.DataFrame({
    "dtype": df.dtypes.astype(str),
    "missing_count": df.isna().sum(),
    "missing_pct": (df.isna().mean() * 100).round(2),
    "unique_values": df.nunique(dropna=True),
}).sort_values("missing_pct", ascending=False)

print(f"Dataset shape: {df.shape}")
print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MiB")
print(f"Exact duplicate rows beyond the first: {df.duplicated().sum()}")
print(f"Missing IDs: {ids.isna().sum()}")
print(f"Rows sharing an ID: {ids.dropna().duplicated(keep=False).sum()}")
print(profile.to_string())
print(target.value_counts(dropna=False))

valid_target = target[target.isin([0, 1])]
if not valid_target.empty:
    print(f"Churn rate among valid labels: {valid_target.mean():.2%}")
```
