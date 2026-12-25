import csv
from database_connector import DatabaseConnector


def main():
    path_to_file = "./source_file.csv"

    row_list = []

    with open(path_to_file, "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            row_list.append(row)

   # print(row_list)

    connector = DatabaseConnector()
    metadata = connector.read_from_db()
    print(metadata)



    
if __name__ == "__main__":
    main()