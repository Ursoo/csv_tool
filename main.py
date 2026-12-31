from database_handler import DatabaseHandler
from csv_handler import CSVHandler
from data_preprocessor import DataPreprocessor


def main():
    csv_handler = CSVHandler()
    csv_data = csv_handler.read_csv()
    #print(csv_data)
    db_handler = DatabaseHandler()
    #print(db_handler.get_data_from_db())
    metadata = db_handler.get_metadata("orders")
    #print(metadata)
    data_preprocessor = DataPreprocessor(metadata= metadata, csv_data= csv_data)
    print(data_preprocessor._is_null_value("abc"))
    """data_preprocessor.validate_data()
    columns = data_preprocessor.get_columns()
    db_handler.write_data("orders", columns, csv_data, 3)
    db_handler.close_connection()"""



if __name__ == "__main__":
    main()
