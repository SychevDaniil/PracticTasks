from models.config import OUTPUT_DIR
import os
from reports import xml_report, json_report


class Report:
    def __init__(self, output_dir=OUTPUT_DIR):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

        self.exporters = {
            "json": json_report.JsonReporter(),
            "xml": xml_report.XmlReporter()
        }

    def export(self, data, report_name, fmt="json"):
        if fmt not in self.exporters:
            raise ValueError("Формат должен быть 'json' или 'xml'")

        path = self.output_dir / f"{report_name}.{fmt}"
        exporter = self.exporters[fmt]
        exporter.export(data, path)

