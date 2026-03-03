import unittest
import math

from test_task_Procedural import parse_line, perimeter, area


class TestParseLine(unittest.TestCase):
    def test_parse_square(self):
        d = parse_line("Square TopRight 1 1 Side 2")
        self.assertEqual(d["shape"], "square")
        self.assertEqual(d["topright"], (1.0, 1.0))
        self.assertEqual(d["side"], 2.0)

    def test_parse_rectangle(self):
        d = parse_line("Rectangle TopRight 2 2 BottomLeft 1 1")
        self.assertEqual(d["shape"], "rectangle")
        self.assertEqual(d["topright"], (2.0, 2.0))
        self.assertEqual(d["bottomleft"], (1.0, 1.0))

    def test_parse_circle(self):
        d = parse_line("Circle Center 1 1 Radius 2")
        self.assertEqual(d["shape"], "circle")
        self.assertEqual(d["center"], (1.0, 1.0))
        self.assertEqual(d["radius"], 2.0)

    def test_parse_unknown_keyword_raises(self):
        with self.assertRaises(ValueError):
            parse_line("Square Foo 1 2 Side 3")


class TestMathProcedural(unittest.TestCase):
    def test_square_area_perimeter(self):
        d = parse_line("Square TopRight 1 1 Side 3")
        self.assertEqual(perimeter(d), 12)
        self.assertEqual(area(d), 9)

    def test_rectangle_area_perimeter(self):
        d = parse_line("Rectangle TopRight 2 2 BottomLeft 1 1")
        self.assertEqual(perimeter(d), 4)
        self.assertEqual(area(d), 1)

    def test_rectangle_abs_works(self):
        # swapped corners still should work
        d = {"shape": "rectangle", "topright": (1.0, 1.0), "bottomleft": (4.0, 5.0)}
        self.assertEqual(area(d), 12)          # width=3, height=4
        self.assertEqual(perimeter(d), 14)     # 2*(3+4)

    def test_circle_area_perimeter(self):
        d = parse_line("Circle Center 0 0 Radius 2")
        self.assertTrue(math.isclose(perimeter(d), 4 * math.pi, rel_tol=1e-9))
        self.assertTrue(math.isclose(area(d), 4 * math.pi, rel_tol=1e-9))

    def test_unknown_shape_raises(self):
        with self.assertRaises(ValueError):
            perimeter({"shape": "triangle"})
        with self.assertRaises(ValueError):
            area({"shape": "triangle"})


if __name__ == "__main__":
    unittest.main()
