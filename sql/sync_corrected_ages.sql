-- Apply once to the existing project table imported from the earlier CSV.
-- The inspection notebook replaced ages outside 18 to 100 with this mean.
ALTER TABLE fintech_churn.savings_customers MODIFY age DOUBLE NOT NULL;

START TRANSACTION;
UPDATE fintech_churn.savings_customers
SET age = 36.24556835252879
WHERE age < 18 OR age > 100;
SELECT ROW_COUNT() AS corrected_ages;
SELECT COUNT(*) AS total_customers,
       SUM(churn_90d = 1) AS churned_customers,
       SUM(age < 18 OR age > 100) AS invalid_ages_remaining
FROM fintech_churn.savings_customers;
COMMIT;
