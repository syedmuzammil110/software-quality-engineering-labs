"""Lab 01 - Exercise 5: Compare the page title before and after refresh()."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 5 - Refresh Verification")
        driver.get("https://www.python.org")
        time.sleep(1)

        title_before = driver.title
        print(f"Title before refresh : {title_before}")
        shot(driver, __file__, "task-05-before-refresh")

        driver.refresh()
        time.sleep(1)

        title_after = driver.title
        print(f"Title after refresh  : {title_after}")
        shot(driver, __file__, "task-05-after-refresh")

        same = title_before == title_after
        print(f"\nTitle remained the same before and after refresh: {same}")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
