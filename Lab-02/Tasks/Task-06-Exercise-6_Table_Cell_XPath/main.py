"""Lab 02 - Exercise 6: Locate a table cell (2nd td of 3rd tr) using XPath."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 6 - Locate a Table Cell with XPath")
        driver.get("https://www.w3schools.com/html/html_tables.asp")
        time.sleep(1)

        # The first data table holds company/contact/country rows.
        xpath = '(//table)[1]//tr[3]/td[2]'
        cell = driver.find_element(By.XPATH, xpath)
        print(f"XPath        : {xpath}")
        print(f"Cell tag     : {cell.tag_name}")
        print(f"Cell text    : {cell.text!r}")

        assert cell.tag_name == "td"
        print("\nLocated the 2nd <td> inside the 3rd <tr> successfully.")
        shot(driver, __file__, "task-06-table-cell-xpath")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
