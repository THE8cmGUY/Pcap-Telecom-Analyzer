# exporters/csv_exporter.py

import csv
from typing import List, Dict


class CSVExporter:
    @staticmethod
    def export(flows: List[Dict], output_file: str):
        if not flows:
            return

        with open(output_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=flows[0].keys())
            writer.writeheader()
            writer.writerows(flows)
