import mysql.connector
from faker import Faker
import random
import schedule
import time
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Connection to mysql Database
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
cursor = db.cursor()

# using Faker to generate fake data
fake = Faker()

def generate_log():
    actions = ["LOGIN", "LOGOUT", "VIEW_PAGE", "DOWNLOAD_FILE", "UPDATE_RECORD"]
    statuses = ["SUCCESS", "FAILURE"]

    return (
        fake.uuid4(),                   # user_id
        random.choice(actions),         # action
        fake.uri_path(),                # resource
        fake.ipv4(),                    # ip_address
        random.choice(statuses),        # status
        fake.sentence()                 # details
    )


# insert log into the database
def insert_log():
    log = generate_log()
    query = """
    INSERT INTO audit_logs (user_id, action, resource, ip_address, status, details)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, log)
    db.commit()
    print(f"[+] Log inserted: {log}")


# for retention rule, delete logs older than 90 days
def cleanup_old_logs():
    query = "DELETE FROM audit_logs WHERE timestamp < NOW() - INTERVAL 90 DAY"
    cursor.execute(query)
    db.commit()
    print("[-] Old logs older than 90 days deleted.")


if __name__ == "__main__":
    # inserting some logs for demonstration
    for _ in range(20):
        insert_log()

    # Schedule daily retention cleanup at midnight
    schedule.every().day.at("00:00").do(cleanup_old_logs)

    print("[*] Audit logging system running. Press Ctrl+C to stop.")

    # Keep script running for scheduled tasks
    while True:
        schedule.run_pending()
        time.sleep(60)
