"""Lab 02 - Example 1: Locate elements by ID, tag name, and CSS selector."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 02 - Example 1: ID / Tag / CSS locators")
        driver.get("https://www.w3schools.com/html/html_forms.asp")
        time.sleep(1)

        elem_id = driver.find_element(By.ID, "fname")
        print(f"Found by ID       : id={elem_id.get_attribute('id')!r} placeholder={elem_id.get_attribute('placeholder')!r}")

        links = driver.find_elements(By.TAG_NAME, "a")
        print(f"Found by TAG_NAME : {len(links)} anchor elements")

        btn = driver.find_element(By.CSS_SELECTOR, 'input[type="submit"]')
        print(f"Found by CSS      : value = {btn.get_attribute('value')!r}")

        assert elem_id.get_attribute("id") == "fname"
        assert len(links) > 0
        shot(driver, __file__, "task-01-example1-locators")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
