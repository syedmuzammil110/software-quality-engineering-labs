"""Lab 04 - Exercise 2: Confirm dialog - dismiss it and read the page result text."""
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
        banner("Lab 04 - Exercise 2: Confirm Dialog")
        goto(driver, "https://demoqa.com/alerts")
        time.sleep(1)
        clean_ads(driver)

        wait = WebDriverWait(driver, 10)

        driver.find_element(By.ID, "confirmButton").click()
        wait.until(EC.alert_is_present())
        confirm = driver.switch_to.alert
        print(f"Confirm text : {confirm.text!r}")
        confirm.dismiss()
        print("Confirm dismissed (Cancel).")
        time.sleep(1)
        result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
        print(f"Page result  : {result.text!r}")
        shot(driver, __file__, "task-02-confirm-dismissed")

        driver.find_element(By.ID, "confirmButton").click()
        wait.until(EC.alert_is_present())
        driver.switch_to.alert.accept()
        time.sleep(1)
        result = driver.find_element(By.ID, "confirmResult")
        print(f"After accept : {result.text!r}")
        shot(driver, __file__, "task-02-confirm-accepted")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
