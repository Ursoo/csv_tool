class DataPreprocessor:
    def __init__(self, metadata, csv_data) -> None:
        self.metadata = metadata
        self.csv_data = csv_data

    def validate_data(self):
        csv_header = list(self.csv_data[0].keys())

    def _check_columns(self, header):
        
        if len(header) != len(self.metadata):
            return False
        
        for column in self.metadata:
            if column["column_name"] != header[column["ordinal_position"] - 1]:
                return False
            
        return True

    def get_columns(self):
        return list(self.csv_data[0].keys())

    def _validate_type(self, column_type, value_type):
        if column_type != value_type:
            return False
        return True

    def _check_nullable(self):
        pass

    def _write_log_data(self):
        pass
