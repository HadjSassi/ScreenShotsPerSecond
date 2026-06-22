import os
import json

class Config:
    def __init__(self, config_path="config.json"):
        # We need to resolve the path relative to where the script is executed
        # Assuming execution from root, 'config.json' is at the root.
        self.config_path = config_path
        self.data = self._load_config()

    def _load_config(self):
        default_config = {
            "debugMode": False,
            "timeInterval": 1,
            "totalRecordingTime": 60,
            "targetUrl": "https://google.com",
            "outputFolder": "selenium_screenshots",
            "username": "",
            "password": "",
            "resolution_width": 1920,
            "resolution_height": 1080
        }
        
        if os.path.exists(self.config_path):
            with open(self.config_path, "r") as f:
                user_config = json.load(f)
                default_config.update(user_config)
        return default_config

    @property
    def debug_mode(self): return self.data.get("debugMode")
    @property
    def interval(self): return self.data.get("timeInterval")
    @property
    def total_time(self): return self.data.get("totalRecordingTime")
    @property
    def target_url(self): return self.data.get("targetUrl")
    @property
    def output_folder(self): return self.data.get("outputFolder")
    @property
    def username(self): return self.data.get("username")
    @property
    def password(self): return self.data.get("password")
    @property
    def width(self): return self.data.get("resolution_width")
    @property
    def height(self): return self.data.get("resolution_height")
