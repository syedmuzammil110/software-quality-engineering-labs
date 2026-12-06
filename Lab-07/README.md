# Lab 07 — Form Validation using Selenium

**Objective:** Automate validation testing for required fields, invalid input,
and boundary conditions, then record the browser's feedback.

| Task folder | Source | What it shows |
|---|---|---|
| `Task-01-Exercise-1_Required_Field_Validation` | Exercise 1 | Empty submit turns the first-name border red |
| `Task-02-Exercise-2_Email_Format_Validation` | Exercise 2 | Invalid emails report a browser `validationMessage`; valid email passes |
| `Task-03-Lab_Task_19_Empty_Form_Errors` | Lab task 19 | Confirms submission is blocked and required fields are flagged |
| `Task-04-Lab_Task_20_Phone_Alpha_Validation` | Lab task 20 | Checks whether the phone field rejects alphabetic input |
| `Task-05-Lab_Task_21_Password_Mismatch` | Lab task 21 | Detects mismatched password confirmation |

## Run

```bash
python run_all.py Lab-07
```

## Findings (recorded in `Output/results/`)

- **Required fields:** submitting empty keeps the form open and highlights
  first name, last name, and mobile in red (`rgb(220, 53, 69)`).
- **Email format:** invalid inputs such as `notanemail` and `user@.com` return a
  browser validation message; a valid address clears it.
- **Phone:** the DemoQA mobile field is `type="text"` with `maxlength="10"` and
  **accepts letters** — a genuine defect (it does not enforce numeric-only input).
- **Password confirmation:** the DemoQA practice form has no password fields, so
  Task 21 uses ParaBank's registration form, which reports
  `Passwords did not match.` and clears the error when both values match.

## Evidence

- `Output/screenshots/` — validation states and error highlights
- `Output/results/` — per-task reports (`task-19/20/21-*.txt`) and console logs
