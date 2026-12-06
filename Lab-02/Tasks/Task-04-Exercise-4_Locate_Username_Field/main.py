"""Lab 02 - Exercise 4: Locate a username field with three different strategies."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 4 - Locate a Username Field (3 strategies)")
        driver.get("https://the-internet.herokuapp.com/login")
        time.sleep(1)

        by_id = driver.find_element(By.ID, "username")
        print(f"1) By.ID           -> tag={by_id.tag_name}, name={by_id.get_attribute('name')}")

        by_name = driver.find_element(By.NAME, "username")
        print(f"2) By.NAME         -> id={by_name.get_attribute('id')}")

        by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
        print(f"3) By.CSS_SELECTOR -> placeholder={by_css.get_attribute('placeholder')!r}")

        by_xpath = driver.find_element(By.XPATH, '//input[@id="username"]')
        print(f"4) By.XPATH        -> type={by_xpath.get_attribute('type')}")

        assert by_id == by_name == by_css == by_xpath
        print("\nAll four strategies resolved to the same element.")
        shot(driver, __file__, "task-04-username-field")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
