import unittest
from RoutingOptimizationSystem import get_route  # Adjust this import according to your file structure

class TestRouting(unittest.TestCase):
    def test_get_route(self):
        origin = "1600 Amphitheatre Parkway, Mountain View, CA"
        destination = "Times Square, New York, NY"
        waypoints = []  # Add waypoints if necessary
        result = get_route(origin, destination, waypoints)
        self.assertIsNotNone(result)
        self.assertIn("legs", result)

if __name__ == "__main__":
    unittest.main()
