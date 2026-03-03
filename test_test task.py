import unittest
import math

from test_task_OOP import parse_line, make_shape, Square, Rectangle, Circle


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
            parse_line("Square What 1 2 Side 3")  


class TestShapes(unittest.TestCase):
    def test_square_area_perimeter(self):
        s = Square(3)
        self.assertEqual(s.perimeter(), 12)
        self.assertEqual(s.area(), 9)

    def test_rectangle_area_perimeter(self):
        r = Rectangle((2, 2), (1, 1))
        self.assertEqual(r.perimeter(), 4)
        self.assertEqual(r.area(), 1)

    def test_rectangle_abs_works(self):
        r = Rectangle((1, 1), (4, 5))  
        self.assertEqual(r.area(), 12)          
        self.assertEqual(r.perimeter(), 14)     

    def test_circle_area_perimeter(self):
        c = Circle((0, 0), 2)
        self.assertTrue(math.isclose(c.perimeter(), 4 * math.pi, rel_tol=1e-9))
        self.assertTrue(math.isclose(c.area(), 4 * math.pi, rel_tol=1e-9))


class TestMakeShape(unittest.TestCase):
    def test_make_shape_returns_correct_type(self):
        obj = make_shape(parse_line("Square TopRight 1 1 Side 2"))
        self.assertIsInstance(obj, Square)

        obj = make_shape(parse_line("Rectangle TopRight 2 2 BottomLeft 1 1"))
        self.assertIsInstance(obj, Rectangle)

        obj = make_shape(parse_line("Circle Center 1 1 Radius 2"))
        self.assertIsInstance(obj, Circle)

    def test_make_shape_unknown_raises(self):
        with self.assertRaises(ValueError):
            make_shape({"shape": "triangle"})


if __name__ == "__main__":
    unittest.main()
