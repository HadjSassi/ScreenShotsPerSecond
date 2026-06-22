# ScreenShotPerSecond

This tool takes a screenshot of a web page every second.

## Configuration

The configuration is stored in `config.json`:

*   `debugMode`:
    *   If `true`, the script will open a browser to show you what's happening.
    *   If `false`, the script will run Selenium in the background (headless mode).
*   `timeInterval`: The interval in seconds between each screenshot (default: 1).
*   `totalRecordingTime`: The total time in seconds to record screenshots (default: 60).

## Usage

Run the `script.py` file to start taking screenshots.
