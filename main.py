from database_reader import DatabaseReader
from database_writer import DatabaseWriter
from csv_handler import CSVHandler


def main():
    csv_handler = CSVHandler()
    print(csv_handler.read_csv())
    reader = DatabaseReader()
    metadata = reader.get_metadata("orders")
    print(metadata)


if __name__ == "__main__":
    main()
