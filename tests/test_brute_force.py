"""Run from the project root with:  python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

# Find brute_force.py and data.py when this test is run directly.
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from brute_force import brute_force
from data import load_dataset

DATASET_DIR = PROJECT_DIR / "datasets"


class TestBruteForce(unittest.TestCase):
    # Classic 4-city example, checked by hand in the report (section 1.1):
    # 0->1 (10), 1->3 (25), 3->2 (30), 2->0 (15) = 80
    M4 = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0],
    ]

    def check_valid_route(self, matrix, route, total_distance, start_city):
        """The route must start and end at start_city, visit every city
        exactly once, and its real length must match the reported distance."""
        self.assertEqual(route[0], start_city)
        self.assertEqual(route[-1], start_city)
        # Before returning home, visit each city exactly once.
        self.assertEqual(sorted(route[:-1]), list(range(len(matrix))))

        route_distance = 0
        for i in range(len(route) - 1):
            route_distance += matrix[route[i]][route[i + 1]]
        self.assertAlmostEqual(route_distance, total_distance, places=6)

    def check_dataset(self, filename, expected_distance):
        """Brute Force must find the known optimal distance of a dataset."""
        _, matrix = load_dataset(str(DATASET_DIR / filename))
        route, total_distance = brute_force(matrix, 0)
        self.assertAlmostEqual(total_distance, expected_distance, places=2)
        self.check_valid_route(matrix, route, total_distance, 0)

    # ---------- known optimal results ----------

    def test_four_cities(self):
        route, total_distance = brute_force(self.M4, 0)
        self.assertEqual(total_distance, 80)
        # The optimal tour or its reverse (same length).
        self.assertIn(route, ([0, 1, 3, 2, 0], [0, 2, 3, 1, 0]))
        self.check_valid_route(self.M4, route, total_distance, 0)

    def test_five_cities(self):
        self.check_dataset("small_5.json", 219.03)

    def test_eight_cities(self):
        self.check_dataset("small_8.json", 280.85)

    def test_ten_cities(self):
        self.check_dataset("small_10.json", 305.92)

    # ---------- start city ----------

    def test_different_start_city(self):
        # The optimal tour length does not depend on where it starts.
        for start_city in range(len(self.M4)):
            route, total_distance = brute_force(self.M4, start_city)
            self.assertEqual(total_distance, 80)
            self.check_valid_route(self.M4, route, total_distance, start_city)

    def test_equal_distances(self):
        # Every move costs 10, so any full trip costs city_count * 10.
        city_count = 5
        matrix = [[0 if i == j else 10 for j in range(city_count)]
                  for i in range(city_count)]
        route, total_distance = brute_force(matrix, 2)
        self.assertEqual(total_distance, city_count * 10)
        self.check_valid_route(matrix, route, total_distance, 2)

    # ---------- edge cases ----------

    def test_two_cities(self):
        route, total_distance = brute_force([[0, 5], [5, 0]], 1)
        self.assertEqual(route, [1, 0, 1])
        self.assertEqual(total_distance, 10)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            brute_force([], 0)
        with self.assertRaises(ValueError):
            brute_force(self.M4, 9)
        with self.assertRaises(ValueError):
            brute_force(self.M4, -1)


if __name__ == "__main__":
    unittest.main()
