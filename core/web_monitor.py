import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from .config_handler import Config

class WebMonitor:
    def __init__(self, config: Config):
        self.config = config
        self.driver = None
        self._ensure_output_dir()

    def _ensure_output_dir(self):
        if not os.path.exists(self.config.output_folder):
            os.makedirs(self.config.output_folder)

    def setup_browser(self):
        """Sets up a Chrome browser with a specified resolution."""
        print(f"Starting browser session (Debug: {self.config.debug_mode}, Resolution: {self.config.width}x{self.config.height})...")
        chrome_options = Options()
        if not self.config.debug_mode:
            chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument(f"--window-size={self.config.width},{self.config.height}")

        self.driver = webdriver.Chrome(options=chrome_options)

    def login(self):
        print(f"Navigating to login page...")
        self.driver.get(self.config.target_url)
        time.sleep(5) 

        try:
            print("Attempting to log in...")
            user_field = self.driver.find_element(By.NAME, "user")
            password_field = self.driver.find_element(By.NAME, "password")
            login_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

            user_field.send_keys(self.config.username)
            password_field.send_keys(self.config.password)
            login_button.click()
            
            print("Login submitted. Waiting for dashboard to load...")
            time.sleep(10)

        except Exception as e:
            print(f"Could not perform login, proceeding assuming session is active: {e}")

    def capture_screenshots(self):
        print(f"Beginning monitoring loop for {self.config.total_time}s (interval: {self.config.interval}s)...")
        start_time = time.time()

        try:
            while time.time() - start_time < self.config.total_time:
                loop_start = time.time()

                timestamp = time.strftime("%Y%m%d-%H%M%S")
                filename = os.path.join(self.config.output_folder, f"screenshot_{timestamp}.png")

                try:
                    self.driver.save_screenshot(filename)
                    print(f"[{time.strftime('%H:%M:%S')}] Captured: {filename}")
                except Exception as e:
                    print(f"Failed to capture screenshot: {e}")

                elapsed = time.time() - loop_start
                sleep_time = self.config.interval - elapsed
                if sleep_time > 0:
                    time.sleep(sleep_time)

        except KeyboardInterrupt:
            print("\nMonitoring stopped by user.")

    def close(self):
        if self.driver:
            print("Closing browser session...")
            self.driver.quit()
