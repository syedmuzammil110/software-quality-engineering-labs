"""Lab 07 - Lab Task 20: Check whether the phone field rejects alphabetic characters."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, clean_ads, get_output_dirs, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 07 - Task 20: Phone Field Rejects Letters?")
        goto(driver, "https://demoqa.com/automation-practice-form")
        time.sleep(1)
        clean_ads(driver)

        phone = driver.find_element(By.ID, "userNumber")
        print(f"type={phone.get_attribute('type')!r} maxlength={phone.get_attribute('maxlength')!r}")

        phone.clear()
        phone.send_keys("abcdefghij")
        value = phone.get_attribute("value")
        letters_accepted = any(ch.isalpha() for ch in value)
        print(f"Typed 'abcdefghij' -> field value: {value!r}")
        print(f"Alphabetic characters accepted by the field: {letters_accepted}")

        # A correct numeric field would strip the letters. Record the actual defect.
        if letters_accepted:
            print("\nDEFECT FOUND: the phone field accepts alphabetic input.")
            print("It is only constrained by maxlength=10 and does not enforce numeric-only input.")
        else:
            print("\nPASS: the phone field rejected alphabetic input.")

        digits_accepted = True
        phone.clear()
        phone.send_keys("0300123456")
        digits_value = phone.get_attribute("value")
        digits_accepted = digits_value.isdigit()
        print(f"\nTyped '0300123456' -> field value: {digits_value!r} (numeric OK: {digits_accepted})")

        _, results = get_output_dirs(__file__)
        report = (
            "Lab 07 - Task 20 Phone Alpha Test\n\n"
            f"type={phone.get_attribute('type')}\n"
            f"maxlength={phone.get_attribute('maxlength')}\n"
            f"value_after_letters={value!r}\n"
            f"letters_accepted={letters_accepted}\n"
            f"result={'FAIL - phone field accepts letters' if letters_accepted else 'PASS - letters rejected'}\n"
        )
        (results / "task-20-phone-report.txt").write_text(report)
        print("Report written to Output/results/task-20-phone-report.txt")

        shot(driver, __file__, "task-20-phone-field")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
