"""Lab 03 - Exercise 4: Record checkbox state, toggle it twice, confirm it returns."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 4 - Checkbox State Verification")
        driver.get("https://the-internet.herokuapp.com/checkboxes")
        time.sleep(1)

        checkbox = driver.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
        initial = checkbox.is_selected()
        print(f"Initial state       : {initial}")

        checkbox.click()
        after_click = checkbox.is_selected()
        print(f"After first click   : {after_click}")
        assert after_click != initial, "Checkbox did not toggle on first click"

        checkbox.click()
        after_second = checkbox.is_selected()
        print(f"After second click  : {after_second}")
        assert after_second == initial, "Checkbox did not return to its original state"

        print("\nCheckbox returned to its original state.")
        shot(driver, __file__, "task-04-checkbox-toggle")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
