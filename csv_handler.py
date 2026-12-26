import csv


class CSVHandler:
    def __init__(self, path_to_csv: str = "./source_file.csv", path_to_log: str = "./error_log.csv") -> None:
        self.path_to_csv = path_to_csv
        self.path_to_log = path_to_log

    def read_csv(self) -> list[dict]:
        row_list = []

        with open(self.path_to_csv, "r") as f:
            reader = csv.DictReader(f)

            for row in reader:
                row_list.append(row)

        return row_list
