"""Lab 06 - Lab Task 18: Save a timestamped screenshot automatically on every test failure."""
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from common.labkit import get_output_dirs, make_driver


class TimestampedFailureTest(unittest.TestCase):
    """Base pattern: any failed/errored test gets a timestamped screenshot in tearDown."""

    def setUp(self) -> None:
        self.driver = make_driver()
        self.shots_dir, _ = get_output_dirs(__file__)

    def tearDown(self) -> None:
        outcome = getattr(self, "_outcome", None)
        failed = False
        if outcome is not None:
            result = outcome.result
            failed = any(test is self for test, _ in result.failures) or any(
                test is self for test, _ in result.errors
            )
        if failed:
            stamp = time.strftime("%Y%m%d-%H%M%S")
            target = self.shots_dir / f"task-18-failure-{stamp}.png"
            self.driver.save_screenshot(str(target))
            print(f"[timestamped failure screenshot] {target}")
        self.driver.quit()

    def test_expected_title_contains_python(self) -> None:
        self.driver.get("https://www.python.org")
        self.assertIn("Python", self.driver.title)

    def test_intentional_failure_on_wrong_title(self) -> None:
        self.driver.get("https://example.com")
        self.assertIn("Python", self.driver.title, "Intentional failure to trigger timestamped capture")


if __name__ == "__main__":
    unittest.main(verbosity=2)
