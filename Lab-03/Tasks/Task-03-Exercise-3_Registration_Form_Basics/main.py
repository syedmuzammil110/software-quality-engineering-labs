"""Lab 03 - Exercise 3: Fill the DemoQA practice form basics and verify values."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, clean_ads, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 3 - Registration Form Basics")
        goto(driver, "https://demoqa.com/automation-practice-form")
        time.sleep(1)
        clean_ads(driver)

        data = {
            "firstName": "Hassan",
            "lastName": "Raza",
            "userEmail": "hassan.raza@example.com",
            "userNumber": "0300123456",
        }
        for field_id, value in data.items():
            field = driver.find_element(By.ID, field_id)
            field.send_keys(value)

        driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()

        print("Verifying entered values:")
        for field_id, value in data.items():
            actual = driver.find_element(By.ID, field_id).get_attribute("value")
            ok = actual == value
            print(f"  {field_id:<12}: {actual!r}  -> {'OK' if ok else 'MISMATCH'}")
            assert ok, f"{field_id} expected {value!r} got {actual!r}"

        male_selected = driver.find_element(By.ID, "gender-radio-1").is_selected()
        print(f"  gender      : Male selected = {male_selected}")
        assert male_selected

        shot(driver, __file__, "task-03-registration-filled")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
