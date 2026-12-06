"""Lab 01 - Exercise 6: Complete navigation test (maximize, two sites, back, forward, refresh)."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 6 - Complete Navigation Test")
        driver.maximize_window()
        driver.set_window_size(1440, 1000)

        driver.get("https://www.python.org")
        time.sleep(1)
        print(f"Site 1 -> Title: {driver.title}")
        print(f"Site 1 -> URL  : {driver.current_url}")
        shot(driver, __file__, "task-06-site-one")

        driver.get("https://www.wikipedia.org")
        time.sleep(1)
        print(f"\nSite 2 -> Title: {driver.title}")
        print(f"Site 2 -> URL  : {driver.current_url}")
        shot(driver, __file__, "task-06-site-two")

        driver.back()
        time.sleep(1)
        print(f"\nAfter back()    -> Title: {driver.title}")
        shot(driver, __file__, "task-06-after-back")

        driver.forward()
        time.sleep(1)
        print(f"After forward() -> Title: {driver.title}")

        driver.refresh()
        time.sleep(1)
        print(f"After refresh() -> Title: {driver.title}")
        shot(driver, __file__, "task-06-after-refresh")
    finally:
        driver.quit()
        print("\nBrowser closed with quit().")


if __name__ == "__main__":
    main()
