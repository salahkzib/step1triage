import json
from pathlib import Path


class SettingsService:
    def __init__(self):
        self.file_path = Path("data/settings.json")

        self.default_settings = {
            "model_path": "",
            "dataset_path": "",
            "theme_mode": "dark",
            "notifications_enabled": True,
            "confidence_threshold": 0.75
        }

    def load_settings(self):
        if not self.file_path.exists():
            self.save_settings(self.default_settings)
            return self.default_settings

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            self.save_settings(self.default_settings)
            return self.default_settings

    def save_settings(self, settings):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(settings, file, indent=4)