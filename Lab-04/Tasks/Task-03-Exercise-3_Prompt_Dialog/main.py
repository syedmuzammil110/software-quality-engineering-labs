"""Lab 04 - Exercise 3: Prompt dialog - enter a name and verify the page response."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from common.labkit import banner, clean_ads, goto, make_driver, shot

NAME = "Hassan Raza"


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 04 - Exercise 3: Prompt Dialog")
        goto(driver, "https://demoqa.com/alerts")
        time.sleep(1)
        clean_ads(driver)

        wait = WebDriverWait(driver, 10)
        driver.find_element(By.ID, "promtButton").click()
        wait.until(EC.alert_is_present())

        prompt = driver.switch_to.alert
        print(f"Prompt message : {prompt.text!r}")
        prompt.send_keys(NAME)
        prompt.accept()
        print(f"Entered        : {NAME!r}")

        time.sleep(1)
        result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
        print(f"Prompt response: {result.text!r}")
        assert NAME in result.text, "Entered name not reflected in the page response"
        shot(driver, __file__, "task-03-prompt-result")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
