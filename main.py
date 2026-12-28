from database_handler import DatabaseHandler
from csv_handler import CSVHandler
from data_preprocessor import DataPreprocessor


def main():
    csv_handler = CSVHandler()
    csv_data = csv_handler.read_csv()
    print(csv_data)
    db_handler = DatabaseHandler()
    metadata = db_handler.get_metadata("orders")
    print(metadata)
    data_preprocessor = DataPreprocessor(metadata= metadata, csv_data= csv_data)
    data_preprocessor.validate_data()


if __name__ == "__main__":
    main()
