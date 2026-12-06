"""Lab 06 - Lab Task 16: Screenshot three different websites."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from common.labkit import banner, make_driver, shot


def main() -> None:
    sites = {
        "task-16-python-org": "https://www.python.org",
        "task-16-wikipedia": "https://www.wikipedia.org",
        "task-16-example-com": "https://example.com",
    }
    driver = make_driver()
    try:
        banner("Lab 06 - Task 16: Screenshots of Three Websites")
        for name, url in sites.items():
            driver.get(url)
            time.sleep(2)
            print(f"{url} -> title: {driver.title!r}")
            shot(driver, __file__, name)
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
