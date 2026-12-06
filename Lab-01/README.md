# Lab 01 — Launch Browser & Navigate URLs

**Objective:** Launch and control Chrome with Selenium and practice page
navigation, history, refresh, titles, and URLs.

| Task folder | Source exercise | What it shows |
|---|---|---|
| `Task-03-Exercise-3_Three_Website_Navigation` | Exercise 3 | Opens three sites, prints title/URL, walks back twice and forward once |
| `Task-04-Exercise-4_Browser_History` | Exercise 4 | Opens three pages, back() twice, forward() once |
| `Task-05-Exercise-5_Refresh_Verification` | Exercise 5 | Compares the page title before and after refresh() |
| `Task-06-Exercise-6_Complete_Navigation_Test` | Exercise 6 | Maximized window, two sites, back, forward, refresh |

## Run

```bash
python run_all.py Lab-01
```

## Evidence

- `Output/screenshots/` — browser state at each navigation step
- `Output/results/` — captured console output per task

## Key methods used

`driver.get()`, `driver.title`, `driver.current_url`, `driver.back()`,
`driver.forward()`, `driver.refresh()`, `driver.maximize_window()`,
`driver.quit()`.
