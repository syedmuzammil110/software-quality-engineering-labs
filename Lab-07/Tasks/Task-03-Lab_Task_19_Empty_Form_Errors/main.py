"""Lab 07 - Lab Task 19: Submit the registration form empty and collect validation errors."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from selenium.webdriver.common.by import By

from common.labkit import banner, clean_ads, goto, make_driver, shot

REQUIRED = {
    "firstName": "First Name",
    "lastName": "Last Name",
    "userNumber": "Mobile Number",
}


def main() -> None:
    driver = make_driver()
    try:
        banner("Lab 07 - Task 19: Required Fields Empty -> Error Messages")
        goto(driver, "https://demoqa.com/automation-practice-form")
        time.sleep(1)
        clean_ads(driver)

        submit_btn = driver.find_element(By.ID, "submit")
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
        driver.execute_script("arguments[0].click();", submit_btn)
        time.sleep(1)

        print("Validation state after empty submit:")
        any_invalid = False
        for field_id, label in REQUIRED.items():
            field = driver.find_element(By.ID, field_id)
            border = field.value_of_css_property("border-color")
            red = "220, 53, 69" in border
            any_invalid = any_invalid or red
            print(f"  {label:<14} id={field_id:<11} border={border:<22} flagged={red}")

        modal_open = any("modal" in (m.get_attribute("class") or "") and m.is_displayed()
                         for m in driver.find_elements(By.CSS_SELECTOR, ".modal-content"))
        print(f"\nForm submitted successfully (modal shown): {modal_open}")
        assert not modal_open, "Form submitted despite empty required fields"
        assert any_invalid, "Expected at least one required field to be flagged invalid"
        print("Result: submission blocked and invalid fields highlighted (PASS).")

        shot(driver, __file__, "task-19-empty-form-errors")

        # Report is written to the results folder for the submission.
        _, results = get_paths(__file__)
        lines = ["Lab 07 - Task 19 Empty Form Validation", ""]
        for field_id, label in REQUIRED.items():
            field = driver.find_element(By.ID, field_id)
            red = "220, 53, 69" in field.value_of_css_property("border-color")
            lines.append(f"{label}: flagged_invalid={red}")
        lines.append(f"form_submitted={modal_open}")
        (results / "task-19-validation-report.txt").write_text("\n".join(lines) + "\n")
        print("Report written to Output/results/task-19-validation-report.txt")
    finally:
        driver.quit()
        print("Browser closed.")


def get_paths(caller):
    from common.labkit import get_output_dirs

    return get_output_dirs(caller)


if __name__ == "__main__":
    main()
