from .config_handler import Config
from .web_monitor import WebMonitor

def main():
    """
    Initializes the configuration and web monitor, then starts the monitoring process.
    """
    config = Config()
    monitor = WebMonitor(config)
    
    try:
        monitor.setup_browser()
        monitor.login()
        monitor.capture_screenshots()
    finally:
        monitor.close()

if __name__ == "__main__":
    main()
