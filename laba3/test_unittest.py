import unittest

from app import Shape


class ShapeAnglesTests(unittest.TestCase):
    def test_triangle_has_three_angles(self):
        self.assertEqual(Shape("triangle").get_angles, 3)

    def test_square_has_four_angles(self):
        self.assertEqual(Shape("square").get_angles, 4)

    def test_rectangle_has_four_angles(self):
        self.assertEqual(Shape("rectangle").get_angles, 4)

    def test_circle_has_no_angles(self):
        self.assertEqual(Shape("circle").get_angles, 0)

    def test_unknown_shape_raises_value_error(self):
        with self.assertRaises(ValueError):
            Shape("hexagon").get_angles


if __name__ == "__main__":
    unittest.main()
