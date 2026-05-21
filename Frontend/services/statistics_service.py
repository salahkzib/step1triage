import json
from pathlib import Path


class StatisticsService:
    def __init__(self):
        self.file_path = Path("data/statistics.json")

        self.default_data = {
            "total_classified": 0,
            "plastics": 0,
            "cardboard": 0,
            "organic_waste": 0,
            "paper": 0,
            "textiles": 0,
            "wood": 0,
            "system_crashes": 0
        }

    def load_statistics(self):
        if not self.file_path.exists():
            self.save_statistics(self.default_data)
            return self.default_data

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            self.save_statistics(self.default_data)
            return self.default_data

    def save_statistics(self, statistics):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(statistics, file, indent=4)

    def increment_crashes(self):
        statistics = self.load_statistics()
        statistics["system_crashes"] += 1
        self.save_statistics(statistics)
        return statistics