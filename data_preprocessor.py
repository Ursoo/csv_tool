class DataPreprocessor:
    def __init__(self, metadata, csv_data) -> None:
        self.metadata = metadata
        self.csv_data = csv_data

    def validate_data(self):
        if self._check_columns():
            print("ok")
        else:
            print("nok")

    def _check_columns(self):
        
        if len(self.csv_data[0].keys()) != len(self.metadata):
            return False
        
        keys_as_list = list(self.csv_data[0].keys())
        
        for column in self.metadata:
            if column[0] != keys_as_list[column[3] - 1]:
                return False
            
        return True

    def _validate_types(self):
        pass

    def _check_nullables(self):
        pass

    def _write_log_data(self):
        pass
