# Lab 04 — Handling Alerts & Pop-ups

**Objective:** Handle JavaScript alert, confirm, and prompt dialogs using the
Selenium `Alert` interface.

| Task folder | Source | What it shows |
|---|---|---|
| `Task-01-Exercise-1_Simple_Alert` | Exercise 1 | Reads and accepts a simple alert |
| `Task-02-Exercise-2_Confirm_Dialog` | Exercise 2 | Dismisses a confirm dialog and reads the page result (also accepts it) |
| `Task-03-Exercise-3_Prompt_Dialog` | Exercise 3 | Enters a name in a prompt and verifies the page response |

## Run

```bash
python run_all.py Lab-04
```

## Evidence

- `Output/screenshots/` — page state after each dialog interaction
- `Output/results/` — console output with alert text and page responses

## Key concept

A JavaScript dialog is **not** an HTML element. Switch to it with
`driver.switch_to.alert`; do not search for its buttons with `find_element()`.
Wait for `EC.alert_is_present()` before switching.
