import unittest

from classifier import _rule_based_classification
from models import MaintenanceResult


class ClassifierTests(unittest.TestCase):
    def test_electrical_high(self):
        result = _rule_based_classification("Motor wiring is damaged and sparking")
        self.assertEqual(result.category, "Electrical")
        self.assertEqual(result.priority, "High")

    def test_mechanical_medium(self):
        result = _rule_based_classification("Conveyor belt is making unusual noise")
        self.assertEqual(result.category, "Mechanical")
        self.assertEqual(result.priority, "Medium")

    def test_sensor_medium(self):
        result = _rule_based_classification("Temperature sensor is not responding")
        self.assertEqual(result.category, "Sensor")
        self.assertEqual(result.priority, "Medium")

    def test_overheating_high(self):
        result = _rule_based_classification("Machine has stopped due to overheating")
        self.assertEqual(result.priority, "High")

    def test_unknown_low(self):
        result = _rule_based_classification("Something is wrong")
        self.assertEqual(result.category, "Unknown")
        self.assertEqual(result.priority, "Low")

    def test_model_rejects_invalid_labels(self):
        with self.assertRaises(Exception):
            MaintenanceResult(
                complaint="Bad label",
                category="Hydraulic",
                priority="Urgent",
                explanation="Invalid categories",
            )


if __name__ == "__main__":
    unittest.main()
