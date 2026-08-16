CREATE DATABASE pcos_prediction_db;
SHOW DATABASES;
CREATE DATABASE IF NOT EXISTS pcos_prediction_db;
USE pcos_prediction_db;
SELECT DATABASE();
USE pcos_prediction_db;
SHOW TABLES;
DESCRIBE prediction_history;
SELECT *
FROM prediction_history
ORDER BY id DESC;
SELECT
    id,
    age,
    weight,
    bmi,
    prediction,
    probability,
    result,
    created_at
FROM prediction_history
ORDER BY id DESC;