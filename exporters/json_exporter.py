# exporters/json_exporter.py

import json
from typing import Dict


class JSONExporter:
    @staticmethod
    def export(data: Dict, output_file: str):
        with open(output_file, "w") as f:
            json.dump(data, f, indent=2)
