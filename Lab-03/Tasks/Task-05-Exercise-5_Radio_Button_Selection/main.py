"""Lab 03 - Exercise 5: Select radio options and confirm only one stays selected."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, clean_ads, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 5 - Radio Button Selection")
        goto(driver, "https://demoqa.com/automation-practice-form")
        time.sleep(1)
        clean_ads(driver)

        radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
        print(f"Gender radio options found: {len(radios)}")
        assert len(radios) == 3

        driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
        states = [r.is_selected() for r in radios]
        print(f"After selecting 'Male'  : {states}")
        assert states == [True, False, False]

        driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']").click()
        states = [r.is_selected() for r in radios]
        print(f"After selecting 'Female': {states}")
        assert states == [False, True, False], "More than one radio stayed selected"

        print("\nOnly one option in the group remains selected.")
        shot(driver, __file__, "task-05-radio-selection")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
