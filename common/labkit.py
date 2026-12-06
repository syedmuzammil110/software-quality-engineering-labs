"""Shared helpers for the Software Quality Engineering lab exercises.

Keeps every exercise script small: consistent Chrome setup, screenshot
capture into the correct Lab-XX/Output/screenshots folder, and a few
page clean-up helpers for ad-heavy demo sites.
"""
from __future__ import annotations

import os
import pathlib
import time

from selenium import webdriver


def repo_root() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parents[1]


def get_lab_dir(caller_file: str) -> pathlib.Path:
    parts = pathlib.Path(caller_file).resolve().parts
    lab = next((p for p in parts if p.startswith("Lab-")), None)
    if lab is None:
        raise RuntimeError("Script is not inside a Lab-XX folder")
    return repo_root() / lab


def get_output_dirs(caller_file: str) -> tuple[pathlib.Path, pathlib.Path]:
    base = get_lab_dir(caller_file) / "Output"
    shots = base / "screenshots"
    results = base / "results"
    shots.mkdir(parents=True, exist_ok=True)
    results.mkdir(parents=True, exist_ok=True)
    return shots, results


def make_driver(headless: bool | None = None, window: str = "1440,1000"):
    if headless is None:
        headless = os.environ.get("HEADFUL", "") != "1"
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={window}")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--no-first-run")
    options.page_load_strategy = "eager"
    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(45)
    width, height = (int(v) for v in window.split(","))
    driver.set_window_size(width, height)
    if not headless:
        driver.maximize_window()
    return driver


def banner(title: str) -> None:
    line = "=" * 60
    print(f"\n{line}\n{title}\n{line}")


def goto(driver, url: str, attempts: int = 3, wait: float = 1.0):
    """Navigate with retries; demoqa's ad-heavy pages occasionally time out."""
    last = None
    for attempt in range(1, attempts + 1):
        try:
            driver.get(url)
            return True
        except Exception as exc:  # transient renderer/network timeout
            last = exc
            print(f"[retry {attempt}/{attempts}] {url} -> {type(exc).__name__}")
            time.sleep(wait)
    raise last


def clean_ads(driver) -> None:
    """Remove the fixed banner/footer/iframes that cover demo page controls."""
    driver.execute_script(
        """
        document.querySelectorAll('#fixedban, footer, #adplus-anchor, iframe').forEach(e => e.remove());
        """
    )


def shot(driver, caller_file: str, name: str) -> pathlib.Path:
    shots_dir, _ = get_output_dirs(caller_file)
    path = shots_dir / (name if name.endswith(".png") else name + ".png")
    driver.save_screenshot(str(path))
    print(f"[screenshot] {path.relative_to(repo_root())}")
    return path


def element_shot(element, caller_file: str, name: str) -> pathlib.Path:
    shots_dir, _ = get_output_dirs(caller_file)
    path = shots_dir / (name if name.endswith(".png") else name + ".png")
    element.screenshot(str(path))
    print(f"[screenshot] {path.relative_to(repo_root())}")
    return path
