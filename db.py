import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST", "mysql-7a3ddb7-adityanarawade9-feb1.a.aivencloud.com"),
            user=os.getenv("DB_USER", "avnadmin"),
            password=os.getenv("DB_PASSWORD", "AVNS_TfJAwL3cAdrc09e2LW_"),
            database=os.getenv("DB_NAME", "defaultdb"),
            port=int(os.getenv("DB_PORT", "18458")),
            connection_timeout=8
        )
    except Error as error:
        print("MySQL Connection Error:", error)
        return None
