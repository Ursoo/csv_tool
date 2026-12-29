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

    def write_data(self, table_name: str, columns, rows, checkpoint=1000):
        query = f"INSERT INTO {table_name} ("
        second_half = f" VALUES("
        for column in columns:
            if column == columns[-1]:
                query += f"{column})"
                second_half += "%s)"
                break
            query += f"{column}, "
            second_half += "%s, "
        query += second_half

        print(query)
        self.cursor.execute("SAVEPOINT good_insert")
        good_rows_before_checkpoint = []

        for row in rows:
            value_tuple = tuple([value for value in row.values()])

            try:
                self.cursor.execute(query, value_tuple)
                good_rows_before_checkpoint.append(value_tuple)
                
                if len(good_rows_before_checkpoint) == checkpoint:
                    self.cursor.execute("RELEASE SAVEPOINT good_insert")
                    self.cursor.execute("SAVEPOINT good_insert")
                    good_rows_before_checkpoint.clear()
            except Exception as e:
                self.cursor.execute("ROLLBACK TO SAVEPOINT good_insert")
                self.cursor.execute("RELEASE SAVEPOINT good_insert")
                
                if good_rows_before_checkpoint:
                    for good_row in good_rows_before_checkpoint:
                        self.cursor.execute(query, good_row)
                    good_rows_before_checkpoint.clear()

                self.cursor.execute("SAVEPOINT good_insert")
                print(e)

        self.conn.commit()

    def get_data_from_db(self):
        query = "SELECT * FROM orders;"
        self.cursor.execute(query)

        return self.cursor.fetchall()

    def close_connection(self):
        self.conn.close()

    def _tuple_to_dict(self, tup):
        return {
            "column_name": tup[0],
            "data_type": tup[1],
            "is_nullable": tup[2],
            "ordinal_position": tup[3],
            "max_length": tup[4],
            "numeric_precision": tup[5]
        }
