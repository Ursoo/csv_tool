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

    def _is_null_value(self, value: str, extra_null_values= [], keep_default_null_values = True, whitespace_is_null = True) -> bool:
        if value is None:
            return True

        if value.isspace():
            if whitespace_is_null:
                return True

        null_values = ["null", "", "n/a", "nan", "none"] if keep_default_null_values else []

        if extra_null_values:
            if not isinstance(extra_null_values, list):
                raise Exception("Invalid argument extra_null_values: Supposed to be list of strings")
            for element in extra_null_values:
                if not isinstance(element, str):
                    raise Exception("Invalid argument for extra_null_values: List is supposed to only have strings")
                null_values.append(element.lower())

        if not null_values:
            return False

        if value.lower() in null_values:
            return True

        return False

    def _write_log_data(self):
        pass
