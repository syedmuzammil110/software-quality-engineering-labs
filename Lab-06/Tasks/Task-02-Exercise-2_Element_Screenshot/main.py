"""Lab 06 - Exercise 2: Capture a screenshot of a specific element (the logo)."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, element_shot, make_driver


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 06 - Exercise 2: Element Screenshot")
        driver.get("https://www.wikipedia.org")
        time.sleep(2)

        logo = driver.find_element(By.CSS_SELECTOR, ".central-featured-logo")
        print(f"Logo size: {logo.size}")
        path = element_shot(logo, __file__, "task-02-logo-element")
        print(f"File exists: {path.exists()}  Size: {path.stat().st_size} bytes")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
