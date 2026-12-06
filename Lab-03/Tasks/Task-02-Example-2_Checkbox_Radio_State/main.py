"""Lab 03 - Example 2: Read a checkbox state before and after clicking."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 03 - Example 2: Checkboxes and Radio Buttons")
        driver.get("https://the-internet.herokuapp.com/checkboxes")
        time.sleep(1)

        checkbox = driver.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
        print(f"Selected before click: {checkbox.is_selected()}")
        checkbox.click()
        print(f"Selected after click : {checkbox.is_selected()}")

        radio_page = "https://demoqa.com/automation-practice-form"
        driver.get(radio_page)
        time.sleep(1)
        from common.labkit import clean_ads

        clean_ads(driver)
        driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
        radio = driver.find_element(By.ID, "gender-radio-1")
        print(f"Radio 'Male' selected: {radio.is_selected()}")
        shot(driver, __file__, "task-02-checkbox-radio")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
