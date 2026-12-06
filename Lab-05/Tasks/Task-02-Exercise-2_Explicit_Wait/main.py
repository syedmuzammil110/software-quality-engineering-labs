"""Lab 05 - Exercise 2: Explicit wait with Expected Conditions."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from common.labkit import banner, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 05 - Exercise 2: Explicit Wait (Expected Conditions)")
        goto(driver, "https://demoqa.com/dynamic-properties")
        wait = WebDriverWait(driver, 15)

        start = time.perf_counter()
        btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
        print(f"Button clickable after {time.perf_counter() - start:.2f}s: {btn.text!r}")
        btn.click()
        print("Button clicked after it became clickable.")

        start = time.perf_counter()
        elem = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
        print(f"Color-change element visible after {time.perf_counter() - start:.2f}s: {elem.text!r}")

        shot(driver, __file__, "task-02-explicit-wait")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
