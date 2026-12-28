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

    def get_metadata(self, table_name: str):
            columns_to_fetch = "SELECT c.column_name, c.data_type, c.is_nullable, c.ordinal_position, c.character_maximum_length, c.numeric_precision "
            table = "FROM information_schema.columns AS c "
            condition = f"WHERE c.table_name = '{table_name}';"
            query = columns_to_fetch + table + condition
    
            self.cursor.execute(query)
            metadata = self.cursor.fetchall()
            metadata = [self._tuple_to_dict(elem) for elem in metadata]

            return metadata

    def close_connection(self):
        self.conn.close

    def _tuple_to_dict(self, tup ):
         return {
              "column_name": tup[0],
              "data_type": tup[1],
              "is_nullable": tup[2],
              "ordinal_position": tup[3],
              "max_length": tup[4],
              "numeric_precision": tup[5]
         }
         
