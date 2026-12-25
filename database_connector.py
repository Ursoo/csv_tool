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

    def read_from_db(self):
        columns_to_fetch = "SELECT c.column_name, c.data_type, c.is_nullable, c.ordinal_position, c.character_maximum_length, c.numeric_precision, cc.constraint_name "
        table = "FROM information_schema.columns AS c LEFT JOIN information_schema.constraint_column_usage AS cc on c.column_name = cc.column_name "
        condition = "WHERE c.table_name = 'orders';"
        query = columns_to_fetch + table + condition
        self.cursor.execute(query)

        return self.cursor.fetchall()
