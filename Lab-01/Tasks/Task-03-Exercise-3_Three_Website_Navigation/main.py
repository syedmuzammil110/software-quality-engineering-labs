"""Lab 01 - Exercise 3: Navigate three websites, then walk history with back/forward."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By  # noqa: F401  (kept for parity with lab notes)

from common.labkit import banner, make_driver, shot


def main() -> None:
    sites = [
        "https://www.python.org",
        "https://www.wikipedia.org",
        "https://example.com",
    ]
    driver = make_driver()
    try:
        banner("Exercise 3 - Three Website Navigation")
        for index, url in enumerate(sites, start=1):
            driver.get(url)
            time.sleep(1)
            print(f"[{index}] URL   : {driver.current_url}")
            print(f"[{index}] Title : {driver.title}")

        shot(driver, __file__, "task-03-third-site")

        driver.back()
        time.sleep(1)
        print(f"\nAfter back() #1 -> Title: {driver.title}")

        driver.back()
        time.sleep(1)
        print(f"After back() #2 -> Title: {driver.title}")
        shot(driver, __file__, "task-03-after-back")

        driver.forward()
        time.sleep(1)
        print(f"After forward() -> Title: {driver.title}")
        shot(driver, __file__, "task-03-after-forward")
    finally:
        driver.quit()
        print("\nBrowser closed with quit().")


if __name__ == "__main__":
    main()
