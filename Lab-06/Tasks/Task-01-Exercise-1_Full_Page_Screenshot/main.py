"""Lab 06 - Exercise 1: Capture a full browser screenshot of Wikipedia."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 06 - Exercise 1: Full Page / Browser Screenshot")
        driver.get("https://www.wikipedia.org")
        time.sleep(2)

        path = shot(driver, __file__, "task-01-wikipedia-fullpage")
        print(f"File exists : {path.exists()}  Size: {path.stat().st_size} bytes")

        b64_len = len(driver.get_screenshot_as_base64())
        png_len = len(driver.get_screenshot_as_png())
        print(f"Base64 data length : {b64_len} chars")
        print(f"PNG byte length    : {png_len} bytes")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
