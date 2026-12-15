import os
from pathlib import Path
import joblib
import mysql.connector
import streamlit as st
import pandas as pd

st.title("Savings Account Churn Dashboard")

with st.form("mysql_connection"):
    password = "Prad@62610"
    connect = st.form_submit_button("Load dashboard")

if connect:
    try:
        with mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "127.0.0.1"),
            port=int(os.getenv("MYSQL_PORT", "3306")),
            user=os.getenv("MYSQL_USER", "root"),
            password=password,
            database=os.getenv("MYSQL_DATABASE", "fintech_churn"),
        ) as conn, conn.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(DISTINCT customer_id),
                       SUM(churn_90d = 1),
                       ROUND(100 * AVG(churn_90d), 2)
                FROM savings_customers
            """)
            customers, churned, churn_rate = cursor.fetchone()
            cursor.execute("""
                SELECT days_since_last_login, account_tenure_months, churn_90d
                FROM savings_customers
            """)
            customer_data = cursor.fetchall()
    except mysql.connector.Error as error:
        st.error(f"MySQL connection or query failed (error {error.errno}).")
    else:
        if customers == 0:
            st.warning("The savings_customers table is empty.")
        else:
            first, second, third = st.columns(3)
            first.metric("Unique customers", f"{customers:,}")
            second.metric("Churned customers", f"{churned:,}")
            third.metric("90-day churn rate", f"{churn_rate:.2f}%")
            customers_df = pd.DataFrame(
                customer_data,
                columns=["days_since_last_login", "account_tenure_months", "churn_90d"]
            )

            customers_df["Login inactivity"] = pd.cut(
                customers_df["days_since_last_login"],
                bins=[-1, 7, 14, 30, float("inf")],
                labels=["0–7 days", "8–14 days", "15–30 days", "31+ days"],
            )

            customers_df["Account tenure"] = pd.cut(
                customers_df["account_tenure_months"],
                bins=[-1, 12, 24, 48, float("inf")],
                labels=["0–12 months", "13–24 months", "25–48 months", "49+ months"],
            )

            for group in ["Login inactivity", "Account tenure"]:
                summary = customers_df.groupby(group, observed=True)["churn_90d"].agg(
                    Customers="size",
                    Churned="sum",
                )
                summary["Churn rate (%)"] = (
                    100 * summary["Churned"] / summary["Customers"]
                ).round(2)

                st.subheader(f"Observed churn by {group.lower()}")
                st.bar_chart(summary["Churn rate (%)"])
                st.dataframe(summary)


st.header("Predicted churn risk")
st.caption("Risk scores for the 20,000 test customers.")
report_path = Path(__file__).parent / "outputs" / "customer_churn_risk_test.csv"

if report_path.is_file():
    risk_report = pd.read_csv(report_path, dtype={"customer_id": "string"})
    risk_report = risk_report.sort_values("churn_score", ascending=False)
    counts = risk_report["risk_level"].value_counts()
    counts = counts.reindex(["High", "Medium", "Low"], fill_value=0)
    st.bar_chart(counts.rename("Customers"))
    st.subheader("Top 20 customers by churn score")
    st.dataframe(risk_report.head(20), hide_index=True)
    st.download_button(
        "Download full risk report",
        data=risk_report.to_csv(index=False),
        file_name=report_path.name,
        mime="text/csv",
    )
else:
    st.warning(f"Place {report_path.name} in the outputs folder.")



st.header("Predict Single Customer")
model_path = Path(__file__).parent / "artifacts" / "churn_model.joblib"

if not model_path.is_file():
    st.warning("Run the model export cell in 02_churn_modeling.ipynb first.")
else:
    bundle = joblib.load(model_path)
    customer = {}

    with st.form("single_customer_prediction"):
        for col in bundle["categorical_cols"]:
            prefix = f"{col}_"
            options = [
                name[len(prefix):]
                for name in bundle["encoded_columns"]
                if name.startswith(prefix)
            ]
            customer[col] = st.selectbox(col.replace("_", " ").title(), options)

        for col in bundle["numeric_cols"]:
            label = col.replace("_", " ").title()
            if col == "age":
                customer[col] = st.number_input(label, 18, 100, 35)
            elif col.endswith("_inr"):
                customer[col] = st.number_input(label, min_value=0.0, step=100.0)
            else:
                customer[col] = st.number_input(label, min_value=0, step=1)

        customer["has_savings_goal"] = int(st.checkbox("Has a savings goal"))
        customer["auto_save_enabled"] = int(st.checkbox("Auto-save enabled"))

        predict = st.form_submit_button("Predict churn risk")

    if predict:
        features = pd.get_dummies(
            pd.DataFrame([customer]),
            columns=bundle["categorical_cols"],
            dtype=int,
        )
        features = features.reindex(columns=bundle["encoded_columns"], fill_value=0)

        numeric_cols = bundle["numeric_cols"]
        features[numeric_cols] = bundle["scaler"].transform(features[numeric_cols])

        score = bundle["model"].predict_proba(features)[0, 1]

        if score >= bundle["high_cutoff"]:
            risk = "High"
        elif score >= bundle["medium_cutoff"]:
            risk = "Medium"
        else:
            risk = "Low"

        st.metric("Predicted 90-day churn probability", f"{score:.2%}")
        st.write(f"**Risk level** · {risk}")
