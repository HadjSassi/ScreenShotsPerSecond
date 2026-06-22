import os
import time
import json
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def load_config():
    config_path = "config.json"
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
    
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            user_config = json.load(f)
            default_config.update(user_config)
            return default_config
    return default_config

def setup_browser(debug_mode, width, height):
    """Sets up a Chrome browser with a specified resolution."""
    chrome_options = Options()
    if not debug_mode:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument(f"--window-size={width},{height}")

    driver = webdriver.Chrome(options=chrome_options)
    return driver

def main():
    config = load_config()
    debug_mode = config["debugMode"]
    interval = config["timeInterval"]
    total_time = config["totalRecordingTime"]
    target_url = config["targetUrl"]
    output_folder = config["outputFolder"]
    username = config["username"]
    password = config["password"]
    width = config["resolution_width"]
    height = config["resolution_height"]

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    print(f"Starting browser session (Debug: {debug_mode}, Resolution: {width}x{height})...")
    driver = setup_browser(debug_mode, width, height)

    print(f"Navigating to login page...")
    driver.get(target_url)
    time.sleep(5) 

    try:
        print("Attempting to log in...")
        user_field = driver.find_element(By.NAME, "user")
        password_field = driver.find_element(By.NAME, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        user_field.send_keys(username)
        password_field.send_keys(password)
        login_button.click()
        
        print("Login submitted. Waiting for dashboard to load...")
        time.sleep(10)

    except Exception as e:
        print(f"Could not perform login, proceeding assuming session is active: {e}")

    print(f"Beginning monitoring loop for {total_time}s (interval: {interval}s)...")
    start_time = time.time()

    try:
        while time.time() - start_time < total_time:
            loop_start = time.time()

            timestamp = time.strftime("%Y%m%d-%H%M%S")
            filename = os.path.join(output_folder, f"screenshot_{timestamp}.png")

            try:
                driver.save_screenshot(filename)
                print(f"[{time.strftime('%H:%M:%S')}] Captured: {filename}")
            except Exception as e:
                print(f"Failed to capture screenshot: {e}")

            elapsed = time.time() - loop_start
            sleep_time = interval - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
    finally:
        print("Closing browser session...")
        driver.quit()

if __name__ == "__main__":
    main()
