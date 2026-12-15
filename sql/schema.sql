CREATE DATABASE IF NOT EXISTS fintech_churn;
USE fintech_churn;

SELECT DATABASE() AS active_database;

USE fintech_churn;

CREATE TABLE IF NOT EXISTS savings_customers (
    customer_id           VARCHAR(64) PRIMARY KEY,
    age                   DOUBLE NOT NULL,
    region                VARCHAR(32) NOT NULL,
    employment_type       VARCHAR(50) NOT NULL,
    annual_income_inr     DOUBLE NOT NULL,
    account_tenure_months SMALLINT NOT NULL,
    app_plan              VARCHAR(32) NOT NULL,
    risk_segment          VARCHAR(32) NOT NULL,
    monthly_transactions  INT NOT NULL,
    monthly_spend_inr     DOUBLE NOT NULL,
    average_balance_inr   DOUBLE NOT NULL,
    failed_payments_6m    INT NOT NULL,
    support_tickets_6m    INT NOT NULL,
    days_since_last_login INT NOT NULL,
    has_savings_goal      TINYINT NOT NULL,
    auto_save_enabled     TINYINT NOT NULL,
    churn_90d             TINYINT NOT NULL
);

DESCRIBE savings_customers;

ALTER TABLE fintech_churn.savings_customers
    MODIFY failed_payments_6m DOUBLE NOT NULL,
    MODIFY days_since_last_login DOUBLE NOT NULL;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(churn_90d = 1) AS churned_customers,
    ROUND(100 * AVG(churn_90d), 2) AS churn_rate_pct
FROM fintech_churn.savings_customers;