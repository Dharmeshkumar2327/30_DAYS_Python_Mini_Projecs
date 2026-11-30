import unittest
from unittest.mock import patch

import dice_race


class DiceRaceTests(unittest.TestCase):
    def test_roll_dice_returns_value_between_one_and_six(self):
        for _ in range(100):
            value = dice_race.roll_dice()
            self.assertGreaterEqual(value, 1)
            self.assertLessEqual(value, 6)

    def test_progress_bar_at_zero(self):
        self.assertEqual(dice_race.progress_bar(0), "[" + "-" * 20 + "]")

    def test_progress_bar_at_target(self):
        self.assertEqual(dice_race.progress_bar(dice_race.TARGET_SCORE),
                         "[" + "#" * 20 + "]")

    def test_progress_bar_does_not_exceed_target(self):
        self.assertEqual(dice_race.progress_bar(100),
                         "[" + "#" * 20 + "]")


if __name__ == "__main__":
    unittest.main()
