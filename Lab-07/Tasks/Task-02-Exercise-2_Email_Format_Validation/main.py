"""Lab 07 - Exercise 2: Email format validation via the browser's validationMessage."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, clean_ads, goto, make_driver, shot


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 07 - Exercise 2: Email Format Validation")
        goto(driver, "https://demoqa.com/automation-practice-form")
        time.sleep(1)
        clean_ads(driver)

        invalid_emails = ["notanemail", "missing@", "@nodomain.com", "user@.com"]
        valid_email = "test@example.com"

        email_field = driver.find_element(By.ID, "userEmail")
        print(f"Field type attribute: {email_field.get_attribute('type')!r}")

        for email in invalid_emails:
            email_field.clear()
            email_field.send_keys(email)
            print(f"Email: {email:<15} -> Validation: {email_field.get_attribute('validationMessage')!r}")

        shot(driver, __file__, "task-02-invalid-email")

        email_field.clear()
        email_field.send_keys(valid_email)
        time.sleep(1)
        valid_msg = email_field.get_attribute("validationMessage")
        print(f"Email: {valid_email:<15} -> Validation: {valid_msg!r}")
        assert valid_msg == "", "Valid email still reports a validation error"
        print("\nValid email passes browser format validation.")
        shot(driver, __file__, "task-02-valid-email")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
