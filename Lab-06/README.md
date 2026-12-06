# Lab 06 — Taking Screenshots

**Objective:** Capture browser and element screenshots for test evidence and
save a screenshot automatically when a test fails.

| Task folder | Source | What it shows |
|---|---|---|
| `Task-01-Exercise-1_Full_Page_Screenshot` | Exercise 1 | Full browser screenshot + Base64/PNG data length |
| `Task-02-Exercise-2_Element_Screenshot` | Exercise 2 | Screenshot of a single page element |
| `Task-03-Exercise-3_Screenshot_On_Failure` | Exercise 3 | unittest saves a screenshot when an assertion fails |
| `Task-04-Lab_Task_16_Three_Website_Screenshots` | Lab task 16 | Screenshots of three different websites |
| `Task-05-Lab_Task_17_Header_Screenshot` | Lab task 17 | Screenshot of only the header section |
| `Task-06-Lab_Task_18_Timestamped_Failure_Screenshot` | Lab task 18 | Timestamped screenshot saved automatically on every failure |

## Run

```bash
python run_all.py Lab-06
```

> **Expected failures:** `Task-03` and `Task-06` intentionally include one
> failing test so the failure-screenshot code runs. `run_all.py` treats those as
> expected passes.

## Evidence

- `Output/screenshots/` — saved PNGs, including the timestamped failure captures
- `Output/results/` — unittest console output

## Key methods used

`driver.save_screenshot()`, `element.screenshot()`,
`driver.get_screenshot_as_base64()`, `driver.get_screenshot_as_png()`.
