# Lab 05 — Waiting Mechanisms (Basic)

**Objective:** Understand and apply implicit and explicit waits for dynamic
web pages.

| Task folder | Source | What it shows |
|---|---|---|
| `Task-01-Exercise-1_Implicit_Wait` | Exercise 1 | Global 10s implicit wait on a delayed element |
| `Task-02-Exercise-2_Explicit_Wait` | Exercise 2 | `WebDriverWait` with `element_to_be_clickable` and `visibility_of_element_located` |
| `Task-03-Labs_Task_Compare_Implicit_Explicit` | Lab task 2 | Times implicit vs explicit wait on the same element |

## Run

```bash
python run_all.py Lab-05
```

## Evidence

- `Output/screenshots/` — the dynamic properties page
- `Output/results/` — console output with observed timings

## Observations

- Implicit wait applies globally to every `find_element` call and can slow a suite.
- Explicit wait targets one condition and returns as soon as it is satisfied.
- Mixing both makes total timing unpredictable; prefer explicit waits.
