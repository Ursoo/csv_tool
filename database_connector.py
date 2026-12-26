import os
import psycopg2
from dotenv import load_dotenv

load_dotenv("./.env")


class DatabaseConnector:
    def __init__(self):
        self.conn = psycopg2.connect(host=os.getenv("DB_HOST"),
                                     port=os.getenv("DB_PORT"),
                                     dbname=os.getenv("DB_NAME"),
                                     user=os.getenv("DB_USER"),
                                     password=os.getenv("DB_PASSWORD"))
        self.cursor = self.conn.cursor()

    def execute_query(self, query: str):
        self.cursor.execute(query)

        return self.cursor.fetchall()
