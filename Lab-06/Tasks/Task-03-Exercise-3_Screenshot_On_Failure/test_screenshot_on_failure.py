"""Lab 06 - Exercise 3: unittest test that saves a screenshot when an assertion fails."""
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from common.labkit import get_output_dirs, make_driver


class ScreenshotOnFailureTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = make_driver()

    def tearDown(self) -> None:
        self.driver.quit()

    def test_intentional_failure_captures_screenshot(self) -> None:
        """Deliberately fails so the failure-screenshot path is exercised."""
        shots_dir, _ = get_output_dirs(__file__)
        try:
            self.driver.get("https://example.com")
            assert "Google" in self.driver.title, "Intentional failure to demonstrate evidence capture"
        except AssertionError:
            stamp = time.strftime("%Y%m%d-%H%M%S")
            target = shots_dir / f"task-03-failure-{stamp}.png"
            self.driver.save_screenshot(str(target))
            print(f"[failure screenshot] {target}")
            raise

    def test_passing_case(self) -> None:
        self.driver.get("https://example.com")
        self.assertIn("Example", self.driver.title)


if __name__ == "__main__":
    unittest.main(verbosity=2)
