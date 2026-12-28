import os
import psycopg2
from dotenv import load_dotenv

load_dotenv("./.env")


class DatabaseHandler:
    def __init__(self):
        self.conn = psycopg2.connect(host=os.getenv("DB_HOST"),
                                     port=os.getenv("DB_PORT"),
                                     dbname=os.getenv("DB_NAME"),
                                     user=os.getenv("DB_USER"),
                                     password=os.getenv("DB_PASSWORD"))
        self.cursor = self.conn.cursor()

    def get_metadata(self, table_name: str) -> list[tuple]:
            columns_to_fetch = "SELECT c.column_name, c.data_type, c.is_nullable, c.ordinal_position, c.character_maximum_length, c.numeric_precision "
            table = "FROM information_schema.columns AS c "
            condition = f"WHERE c.table_name = '{table_name}';"
            query = columns_to_fetch + table + condition
    
            self.cursor.execute(query)
            metadata = self.cursor.fetchall()

            return metadata

    def close_connection(self):
        self.conn.close
