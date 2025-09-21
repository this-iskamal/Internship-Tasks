# Audit Logging Implementation

First, I prepared the MySQL database and created the audit_logs table using db_setup.sql. Then, I installed the necessary Python libraries (Faker, mysql-connector-python, schedule, python-dotenv). Using Faker, I generated fake audit logs and stored them in the database via mysql-connector. I also implemented a retention rule to automatically delete records older than 90 days to avoid storage overload. For security, I created a read-only user for audit logs, as they are immutable.  
I took reference about Audit Logging from: https://www.datadoghq.com/knowledge-center/audit-logging/
