# Lab 02 — Locating Web Elements

**Objective:** Practice the Selenium locator strategies — ID, name, class name,
tag name, link text, partial link text, CSS selector, and XPath.

| Task folder | Source | What it shows |
|---|---|---|
| `Task-01-Example-1_Locator_Strategies` | Example 1 | Locating by ID, tag name, and CSS selector |
| `Task-02-Example-2_XPath_Expressions` | Example 2 | XPath with attribute, text(), contains(), parent/child |
| `Task-03-Exercise-3_Count_Links_Wikipedia` | Exercise 3 | Counts all `<a>` elements on Wikipedia |
| `Task-04-Exercise-4_Locate_Username_Field` | Exercise 4 | Finds one username field with four strategies |
| `Task-05-Exercise-5_CSS_Text_Inputs` | Exercise 5 | Finds all `input[type="text"]` with a CSS selector |
| `Task-06-Exercise-6_Table_Cell_XPath` | Exercise 6 | XPath for the 2nd `<td>` of the 3rd `<tr>` |

## Run

```bash
python run_all.py Lab-02
```

## Evidence

- `Output/screenshots/` — the pages used for each locator task
- `Output/results/` — console output showing matched elements and counts

## Key concepts

- `find_element()` returns one element; `find_elements()` returns a list.
- Prefer relative XPath (`//`) over absolute XPath (fragile).
