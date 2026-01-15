import csv
import os


class CSVWriter:
    def __init__(self, file_path):
        self.file_path = file_path

    def write_results(self, data):
        with open(self.file_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        print(f"Results saved in {self.file_path}")

