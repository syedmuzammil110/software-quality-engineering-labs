"""Lab 06 - Lab Task 17: Capture only the header section of a website."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, element_shot, make_driver


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 06 - Task 17: Header Section Screenshot")
        driver.get("https://www.python.org")
        time.sleep(2)

        header = driver.find_element(By.TAG_NAME, "header")
        print(f"Header element: <{header.tag_name}> size={header.size}")
        path = element_shot(header, __file__, "task-17-header-section")
        print(f"File exists: {path.exists()}  Size: {path.stat().st_size} bytes")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
