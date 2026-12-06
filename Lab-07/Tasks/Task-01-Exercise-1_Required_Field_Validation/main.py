"""Lab 07 - Exercise 1: Required field validation on the DemoQA practice form."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, clean_ads, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 07 - Exercise 1: Required Field Validation")
        goto(driver, "https://demoqa.com/automation-practice-form")
        time.sleep(1)
        clean_ads(driver)

        first_name = driver.find_element(By.ID, "firstName")
        border_before = first_name.value_of_css_property("border-color")
        print(f"Border color BEFORE submit: {border_before}")

        submit_btn = driver.find_element(By.ID, "submit")
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
        driver.execute_script("arguments[0].click();", submit_btn)
        time.sleep(1)

        border_after = first_name.value_of_css_property("border-color")
        print(f"Border color AFTER submit : {border_after}")

        # The red highlight indicates failed validation.
        is_red = "220, 53, 69" in border_after or "dc3545" in border_after.lower()
        print(f"Field highlighted as invalid (red): {is_red}")
        print("Required <input> elements:", len(driver.find_elements(By.CSS_SELECTOR, "input[required]")))

        shot(driver, __file__, "task-01-required-field-validation")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
