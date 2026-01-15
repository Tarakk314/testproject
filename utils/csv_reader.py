import csv
import os

class CSVReader:
    def __init__(self,file_path):

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found : {file_path}")
        self.file_path = file_path

    def get_test_data(self):
        data = []
        with open(self.file_path, mode="r", encoding="utf-8") as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                data.append(row)
        return data






