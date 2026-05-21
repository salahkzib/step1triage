import json
from pathlib import Path
from datetime import datetime


class NotificationService:
    def __init__(self):
        self.file_path = Path("data/notifications.json")

    def load_notifications(self):
        if not self.file_path.exists():
            return []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []

    def save_notifications(self, notifications):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(notifications, file, indent=4)

    def add_notification(self, message, level="info"):
        notifications = self.load_notifications()

        new_notification = {
            "message": message,
            "level": level,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        notifications.insert(0, new_notification)
        self.save_notifications(notifications)

        return new_notification