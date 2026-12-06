"""Lab 03 - Example 1: Type into a field, clear it, retype, and submit."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 03 - Example 1: Text Input, Clear, Submit")
        driver.get("https://www.google.com")
        time.sleep(1)

        search = driver.find_element(By.NAME, "q")
        search.send_keys("Selenium WebDriver tutorial")
        print(f"Typed first query : {search.get_attribute('value')!r}")

        search.clear()
        search.send_keys("Software Quality Engineering")
        print(f"After clear/retype: {search.get_attribute('value')!r}")
        shot(driver, __file__, "task-01-search-field")

        search.send_keys(Keys.RETURN)
        time.sleep(2)
        print(f"Results page title: {driver.title}")
        shot(driver, __file__, "task-01-results-page")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
