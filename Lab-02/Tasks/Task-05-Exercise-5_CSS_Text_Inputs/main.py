"""Lab 02 - Exercise 5: Find all text inputs on a form page with a CSS selector."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Exercise 5 - Text Inputs with CSS Selector")
        driver.get("https://www.w3schools.com/html/html_forms.asp")
        time.sleep(1)

        text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
        print(f'Number of input[type="text"] elements: {len(text_inputs)}')
        for index, field in enumerate(text_inputs, start=1):
            print(
                f"  {index}. id={field.get_attribute('id')!r} "
                f"name={field.get_attribute('name')!r} "
                f"placeholder={field.get_attribute('placeholder')!r}"
            )

        assert len(text_inputs) > 0, "No text inputs found on the page"
        shot(driver, __file__, "task-05-css-text-inputs")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
