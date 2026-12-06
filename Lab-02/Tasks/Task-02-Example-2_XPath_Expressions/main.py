"""Lab 02 - Example 2: XPath expressions (attribute, text, contains, parent-child)."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 02 - Example 2: XPath expressions")
        driver.get("https://www.w3schools.com/html/html_forms.asp")
        time.sleep(1)

        by_name = driver.find_element(By.XPATH, '//input[@id="fname"]')
        print(f"XPath attribute    : //input[@id=\"fname\"] -> {by_name.get_attribute('placeholder')!r}")

        by_text = driver.find_element(By.XPATH, '//a[normalize-space()="HTML Forms"]')
        print(f"XPath text()       : {by_text.text!r}")

        by_contains = driver.find_element(By.XPATH, '//a[contains(text(),"HTML")]')
        print(f"XPath contains()   : {by_contains.text!r}")

        parent_child = driver.find_elements(By.XPATH, '//form/input')
        print(f"XPath parent-child : {len(parent_child)} input elements inside forms")

        shot(driver, __file__, "task-02-example2-xpath")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
