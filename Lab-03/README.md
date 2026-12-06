# Lab 03 — Interacting with Form Elements

**Objective:** Type into fields, clear text, click checkboxes and radio buttons,
and select dropdown options, then verify the resulting state.

| Task folder | Source | What it shows |
|---|---|---|
| `Task-01-Example-1_Text_Input_Clear_Submit` | Example 1 | Type, clear, retype, and submit a search |
| `Task-02-Example-2_Checkbox_Radio_State` | Example 2 | Reads checkbox state and selects a radio option |
| `Task-03-Exercise-3_Registration_Form_Basics` | Exercise 3 | Fills DemoQA name/email/mobile and verifies values |
| `Task-04-Exercise-4_Checkbox_State` | Exercise 4 | Toggles a checkbox twice and confirms it resets |
| `Task-05-Exercise-5_Radio_Button_Selection` | Exercise 5 | Confirms only one radio in a group stays selected |
| `Task-06-Exercise-6_Dropdown_Selection` | Exercise 6 | Selects by visible text, index, and value |

## Run

```bash
python run_all.py Lab-03
```

## Evidence

- `Output/screenshots/` — filled forms, checkbox/radio state, dropdown selection
- `Output/results/` — console output with verification results

## Key methods used

`send_keys()`, `clear()`, `click()`, `is_selected()`, `Keys.RETURN`, and the
`Select` helper class.
