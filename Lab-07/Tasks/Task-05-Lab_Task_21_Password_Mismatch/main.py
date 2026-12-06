"""Lab 07 - Lab Task 21: Password confirmation mismatch validation.

The DemoQA practice form has no password fields, so this task uses
ParaBank's public registration form, which exposes a real password and
repeated-password pair plus a server-side validation message.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, get_output_dirs, make_driver, shot

URL = "https://parabank.parasoft.com/parabank/register.htm"


def find_mismatch_message(driver):
    for err in driver.find_elements(By.CSS_SELECTOR, "span.error"):
        text = err.text.strip()
        if text:
            return text
    return ""


def submit_with_passwords(driver, password: str, confirm: str) -> str:
    driver.get(URL)
    time.sleep(1)
    driver.find_element(By.ID, "customer.firstName").send_keys("Hassan")
    driver.find_element(By.ID, "customer.lastName").send_keys("Raza")
    driver.find_element(By.ID, "customer.password").send_keys(password)
    driver.find_element(By.ID, "repeatedPassword").send_keys(confirm)
    register = driver.find_element(By.CSS_SELECTOR, "input[value='Register']")
    driver.execute_script("arguments[0].click();", register)
    time.sleep(2)
    messages = [e.text.strip() for e in driver.find_elements(By.CSS_SELECTOR, "span.error") if e.text.strip()]
    return next((m for m in messages if "password" in m.lower()), "")


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 07 - Task 21: Password Confirmation Mismatch")
        driver.get(URL)
        time.sleep(1)
        password_fields = driver.find_elements(By.CSS_SELECTOR, "input[type='password']")
        print(f"Password fields found: {len(password_fields)}")
        shot(driver, __file__, "task-21-registration-form")

        mismatch = submit_with_passwords(driver, "Secret123", "SecretXYZ")
        print(f"Mismatched passwords -> error: {mismatch!r}")
        assert "did not match" in mismatch.lower(), "Expected a password mismatch error"
        shot(driver, __file__, "task-21-mismatch-error")

        matched = submit_with_passwords(driver, "Secret123", "Secret123")
        print(f"Matching passwords   -> password error: {matched!r}")
        assert "did not match" not in matched.lower(), "Matching passwords should clear the mismatch error"
        print("\nMismatch flagged by the form; matching values remove that error (PASS).")

        _, results = get_output_dirs(__file__)
        (results / "task-21-password-report.txt").write_text(
            "Lab 07 - Task 21 Password Confirmation Test\n\n"
            f"mismatch_error={mismatch!r}\n"
            f"matching_error={matched!r}\n"
            "result=PASS - mismatch detected, matching passwords accepted\n"
        )
        print("Report written to Output/results/task-21-password-report.txt")
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    main()
