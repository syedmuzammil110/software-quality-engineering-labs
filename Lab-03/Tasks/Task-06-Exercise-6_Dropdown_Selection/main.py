"""Lab 03 - Exercise 6: Select a dropdown option by text, index, and value."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 6 - Dropdown Selection")
        driver.get("https://the-internet.herokuapp.com/dropdown")
        time.sleep(1)

        dropdown = Select(driver.find_element(By.ID, "dropdown"))
        print("Available options:", [o.text for o in dropdown.options])

        dropdown.select_by_visible_text("Option 1")
        print(f"select_by_visible_text('Option 1') -> {dropdown.first_selected_option.text!r}")

        dropdown.select_by_index(2)
        print(f"select_by_index(2)                 -> {dropdown.first_selected_option.text!r}")

        dropdown.select_by_value("1")
        print(f"select_by_value('1')               -> {dropdown.first_selected_option.text!r}")

        selected = dropdown.first_selected_option.text
        assert selected == "Option 1"
        shot(driver, __file__, "task-06-dropdown")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
