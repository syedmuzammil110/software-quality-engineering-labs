"""Lab 01 - Exercise 4: Browser history with back() twice and forward() once."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from common.labkit import banner, make_driver, shot


def main() -> None:
    pages = [
        "https://www.python.org",
        "https://www.wikipedia.org",
        "https://www.w3schools.com",
    ]
    driver = make_driver()
    try:
        banner("Exercise 4 - Browser History")
        for page in pages:
            driver.get(page)
            time.sleep(1)
            print(f"Opened -> {driver.title}")

        driver.back()
        driver.back()
        time.sleep(1)
        after_back = driver.title
        print(f"\nAfter back() x2 -> Title: {after_back}")
        shot(driver, __file__, "task-04-after-two-backs")

        driver.forward()
        time.sleep(1)
        after_forward = driver.title
        print(f"After forward() -> Title: {after_forward}")
        shot(driver, __file__, "task-04-after-forward")

        assert after_back != after_forward, "History did not move as expected"
        print("\nHistory navigation behaved as expected.")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
