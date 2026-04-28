import json
import os

class SubscriptionRepository:
    def __init__(self, file_path):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump([], f)

    def get_all(self):
        with open(self.file_path, 'r') as f:
            return json.load(f)

    def save_all(self, data):
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=4)