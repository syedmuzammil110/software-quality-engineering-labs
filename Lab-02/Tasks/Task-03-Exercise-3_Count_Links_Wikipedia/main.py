"""Lab 02 - Exercise 3: Count all links on the Wikipedia homepage using By.TAG_NAME."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 3 - Count Links on Wikipedia")
        driver.get("https://www.wikipedia.org")
        time.sleep(1)

        links = driver.find_elements(By.TAG_NAME, "a")
        print(f"Total anchor (<a>) elements found: {len(links)}")
        print("First 5 link texts:")
        for link in links[:5]:
            print(f"  - {link.text.strip()!r}")

        assert len(links) > 0, "Expected at least one link on Wikipedia"
        shot(driver, __file__, "task-03-wikipedia-links")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
