"""Lab 04 - Exercise 1: Trigger the simple JavaScript alert, read it, and accept it."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from common.labkit import banner, clean_ads, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 04 - Exercise 1: Simple Alert")
        goto(driver, "https://demoqa.com/alerts")
        time.sleep(1)
        clean_ads(driver)

        driver.find_element(By.ID, "alertButton").click()
        WebDriverWait(driver, 10).until(EC.alert_is_present())

        alert = driver.switch_to.alert
        print(f"Alert text: {alert.text!r}")
        assert alert.text.strip() != ""
        alert.accept()
        print("Alert accepted (OK).")
        shot(driver, __file__, "task-01-simple-alert")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
