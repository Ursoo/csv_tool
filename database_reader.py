from database_connector import DatabaseConnector


class DatabaseReader:
    def __init__(self):
        self.connection = DatabaseConnector()

    def get_metadata(self, table_name: str) -> list[tuple]:
        columns_to_fetch = "SELECT c.column_name, c.data_type, c.is_nullable, c.ordinal_position, c.character_maximum_length, c.numeric_precision, cc.constraint_name "
        table = "FROM information_schema.columns AS c LEFT JOIN information_schema.constraint_column_usage AS cc on c.column_name = cc.column_name "
        condition = f"WHERE c.table_name = '{table_name}';"
        query = columns_to_fetch + table + condition

        metadata = self.connection.execute_query(query)
        return metadata
        
