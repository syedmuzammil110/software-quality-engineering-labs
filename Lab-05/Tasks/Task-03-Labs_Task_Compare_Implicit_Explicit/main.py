"""Lab 05 - Lab Task: Compare implicit versus explicit wait timing on the same page."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from common.labkit import banner, goto, make_driver

URL = "https://demoqa.com/dynamic-properties"


def time_implicit() -> float:
    driver = make_driver()
    try:
        driver.implicitly_wait(15)
        goto(driver, URL)
        start = time.perf_counter()
        driver.find_element(By.ID, "visibleAfter")
        return time.perf_counter() - start
    finally:
        driver.quit()


def time_explicit() -> float:
    driver = make_driver()
    try:
        goto(driver, URL)
        wait = WebDriverWait(driver, 15)
        start = time.perf_counter()
        wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
        return time.perf_counter() - start
    finally:
        driver.quit()


def main() -> None:
    banner("Lab 05 - Comparison: Implicit vs Explicit Wait")
    implicit_secs = time_implicit()
    explicit_secs = time_explicit()

    print(f"Implicit wait (find_element) time : {implicit_secs:.2f}s")
    print(f"Explicit wait (visibility_of) time: {explicit_secs:.2f}s")

    print("\nObservation:")
    print("- Both waits block until the delayed element is ready.")
    print("- Implicit wait applies globally to every find_element call, which can slow the whole suite.")
    print("- Explicit wait targets one condition and returns as soon as it is met (or visibility is reached).")
    print("- Mixing both in one test makes total timing unpredictable, so prefer explicit waits.")


if __name__ == "__main__":
    main()
