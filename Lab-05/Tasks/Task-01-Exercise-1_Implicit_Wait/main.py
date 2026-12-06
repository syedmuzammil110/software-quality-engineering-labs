"""Lab 05 - Exercise 1: Implicit wait on demoqa dynamic-properties."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 05 - Exercise 1: Implicit Wait")
        driver.implicitly_wait(10)
        goto(driver, "https://demoqa.com/dynamic-properties")
        time.sleep(1)

        start = time.perf_counter()
        btn = driver.find_element(By.ID, "enableAfter")
        elapsed = time.perf_counter() - start
        print(f"Button located   : {btn.text!r}")
        print(f"Implicit wait took approximately {elapsed:.2f}s for the button to exist")

        assert btn.is_displayed()
        shot(driver, __file__, "task-01-implicit-wait")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
