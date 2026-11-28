# Real Time Cryptocurrency Fraud Detection Pipeline using Kafka, Pyspark, PostgreSQL and sckitlearn ML modules.

## What this project is about:
 This project combines Big Data technologies to process the data real time along with Machine Learning inference to detect Fraudulent Cryptocurrency accounts by looking at their account activity. 

## Technology Stack/Pipeline
Kafka --> Pyspark --> PostgreSQL --> ML model --> Streamlit Dashboard

1. Kafka producer ingests real time data, puts in a kafka topic which the consumer subscribes to.

2. Pyspark consumer receives the data as it arrives from the kafka topic, performs aggregations on the records.

3. Pyspark sends the records to a PostgreSQL database.

4. Data is loaded from the database and preprocessed.

5. ML inference is performed on the data by 6 different models and the results are compared.

6. The results of the models are displayed on a streamlit dashboard.

## Models Comparison and results
| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Dummy Classifier | 0.66 | 0.66 | 0.66 | 0.66 |
| Logistic Regression | 0.78 | 0.79 | 0.78 | 0.69 |
| Decision Tree Classifier | 0.95 | 0.95 | 0.95 | 0.95 |
| Random Forest Classifier | 0.98 | 0.98 | 0.98 | 0.98 |
| SVM | 0.78 | 0.81 | 0.78 | 0.69 |
| XGBoost | 0.99 | 0.99 | 0.99 | 0.99 |
- From these results: It can be seen that the overall best model is the XGBoost across all measures: 
accuracy, precision, recall and F1.

- The most precise models were SVM and Logistic regression both with a precision of 1.00.

- Ranking by F1 score (best to worst):
    1. XGBoost
    2. Random Forest
    3. Decision Tree
    4. SVM
    5. Logistic Regression
    6. Dummy Classifier

You can find the confusion matrices of the models in data folder

## Steps to reproduce

1. Download and install Kafka version 3.9, by following the steps at https://kafka.apache.org/20/getting-started/quickstart/

2. Download and install pyspark and hadoop by following the steps at 
https://spark.apache.org/docs/latest/api/python/getting_started/install.html
https://www.youtube.com/watch?v=lvEN48bWO0o credits to the rightful owner

3. Start the kafka zookeeper and server and create a topic called transactions. The exact commands are available in
Kafka Commands for Windows and Kafka Commands for Linux

4. Create the 2 tables: transactions and token_stats in PostgreSQL using the code available in transactions.sql and token_stats.sql

5. Submit the spark job using the command available in consumer.py, along with the dependencies

6. Run producer.py

7. After all the records have been written, open the dashboard using "streamlit run dashboard.py"

Thank you for reading.




