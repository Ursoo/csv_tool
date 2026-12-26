from database_connector import DatabaseConnector


class DatabaseWriter:
    def __init__(self):
        self.connection = DatabaseConnector()