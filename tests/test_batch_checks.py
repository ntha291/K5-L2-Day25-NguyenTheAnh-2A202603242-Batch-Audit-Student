import math
import unittest

from src.batch_checks import batch_rule_yaw


class Neighbors:
    def __init__(self, cars):
        self.cars = cars

    def neighbors(self, bike, radius):
        return [self.cars[bike["id"]]]


class BatchYawRuleTests(unittest.TestCase):
    def test_flags_cyclist_reverse_headings_when_ratio_exceeds_threshold(self):
        bikes = [{"id": n, "label": "Cyclist", "x": 0.0, "y": 0.0, "yaw": math.pi}
                 for n in range(3)]
        bikes.extend({"id": n, "label": "Cyclist", "x": 0.0, "y": 0.0, "yaw": 0.0}
                     for n in range(3, 5))
        cars = {bike["id"]: {"label": "Car", "x": 2.0, "y": 0.0, "yaw": 0.0}
                for bike in bikes}

        result = batch_rule_yaw(bikes, Neighbors(cars))

        self.assertTrue(result["flag"])
        self.assertEqual(result["type"], "L-YAW")
        self.assertEqual(result["evidence"]["n_cyclist_reverse"], 3)
        self.assertEqual(result["evidence"]["cyclist_reverse_ratio"], 0.6)

    def test_does_not_flag_when_too_few_cyclist_car_pairs(self):
        bikes = [{"id": n, "label": "Cyclist", "x": 0.0, "y": 0.0, "yaw": math.pi}
                 for n in range(4)]
        cars = {bike["id"]: {"label": "Car", "x": 2.0, "y": 0.0, "yaw": 0.0}
                for bike in bikes}

        result = batch_rule_yaw(bikes, Neighbors(cars))

        self.assertFalse(result["flag"])
        self.assertEqual(result["type"], "L-NONE")
        self.assertEqual(result["evidence"]["cyclist_reverse_ratio"], 1.0)
        self.assertEqual(result["evidence"]["n_cyclist_car_pairs"], 4)


if __name__ == "__main__":
    unittest.main()
