import unittest

from services.tm1637 import TM1637


class TM1637StateTest(unittest.TestCase):
    def test_brightness_is_clamped_to_supported_range(self) -> None:
        display = TM1637(24, 23)

        display.set_brightness(2.0)
        self.assertEqual(display._TM1637__brightness, 7)

        display.set_brightness(-1.0)
        self.assertEqual(display._TM1637__brightness, 0)

    def test_brightness_and_display_state_are_instance_local(self) -> None:
        first = TM1637(24, 23)
        second = TM1637(25, 22)

        first.set_brightness(1.0)
        first.show_double_point(True)

        self.assertEqual(second._TM1637__brightness, 0)
        self.assertFalse(second._TM1637__double_point)

    def test_show_rejects_wrong_data_shape_and_values(self) -> None:
        display = TM1637(24, 23)

        with self.assertRaises(ValueError):
            display.show([1, 2, 3])
        with self.assertRaises(ValueError):
            display.show([1, 2, 3, 16])


if __name__ == "__main__":
    unittest.main()
