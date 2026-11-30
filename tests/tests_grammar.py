
import unittest

from core.box3d import Box3D
from core.scope import Scope
from core.grammar import split_x, get_longest_axis, get_random_split_position


class TestSplitX(unittest.TestCase):

    def setUp(self):
        self.box = Box3D(0, 100, 0, 50, 0, 80)
        self.scope = Scope(self.box, "INTERIOR")

    def test_split_coordinates(self):
        left, right = split_x(self.scope, 40)

        self.assertEqual(left.box.min_x, 0)
        self.assertEqual(left.box.max_x, 40)

        self.assertEqual(right.box.min_x, 40)
        self.assertEqual(right.box.max_x, 100)

    def test_preserves_y_and_z_coordinates(self):
        left, right = split_x(self.scope, 40)

        for child in (left, right):
            self.assertEqual(child.box.min_y, 0)
            self.assertEqual(child.box.max_y, 50)
            self.assertEqual(child.box.min_z, 0)
            self.assertEqual(child.box.max_z, 80)

    def test_children_have_section_symbol(self):
        left, right = split_x(self.scope, 40)

        self.assertEqual(left.symbol, "SECTION")
        self.assertEqual(right.symbol, "SECTION")

    def test_original_scope_is_not_modified(self):
        original_box = self.scope.box.copy()
        original_symbol = self.scope.symbol

        split_x(self.scope, 40)

        self.assertEqual(self.scope.box.min_x, original_box.min_x)
        self.assertEqual(self.scope.box.max_x, original_box.max_x)
        self.assertEqual(self.scope.box.min_y, original_box.min_y)
        self.assertEqual(self.scope.box.max_y, original_box.max_y)
        self.assertEqual(self.scope.box.min_z, original_box.min_z)
        self.assertEqual(self.scope.box.max_z, original_box.max_z)
        self.assertEqual(self.scope.symbol, original_symbol)

    def test_split_at_min_x_raises_error(self):
        with self.assertRaises(ValueError):
            split_x(self.scope, 0)

    def test_split_at_max_x_raises_error(self):
        with self.assertRaises(ValueError):
            split_x(self.scope, 100)

    def test_split_outside_bounds_raises_error(self):
        with self.assertRaises(ValueError):
            split_x(self.scope, -10)

        with self.assertRaises(ValueError):
            split_x(self.scope, 110)


    def test_get_longest_axis_x(self):
        box = Box3D(0, 100, 0, 50, 0, 80)
        self.assertEqual(get_longest_axis(box), "X")

    def test_get_longest_axis_y(self):
        box = Box3D(0, 50, 0, 100, 0, 80)
        self.assertEqual(get_longest_axis(box), "Y")

    def test_get_longest_axis_z(self):
        box = Box3D(0, 50, 0, 80, 0, 100)
        self.assertEqual(get_longest_axis(box), "Z")

    def test_get_longest_axis_tie(self):
        box = Box3D(0, 100, 0, 100, 0, 50)
        self.assertEqual(get_longest_axis(box), "X")


    def test_random_split_position_x(self):
        box = Box3D(0, 100, 0, 50, 0, 80)

        position = get_random_split_position(box, "X")

        self.assertGreaterEqual(position, 35)
        self.assertLessEqual(position, 65)


    def test_random_split_position_y(self):
        box = Box3D(0, 100, 0, 50, 0, 80)

        position = get_random_split_position(box, "Y")

        self.assertGreaterEqual(position, 17.5)
        self.assertLessEqual(position, 32.5)


    def test_random_split_position_z(self):
        box = Box3D(0, 100, 0, 50, 0, 80)

        position = get_random_split_position(box, "Z")

        self.assertGreaterEqual(position, 28)
        self.assertLessEqual(position, 52)


    def test_invalid_axis_raises_error(self):
        box = Box3D(0, 100, 0, 50, 0, 80)

        with self.assertRaises(ValueError):
            get_random_split_position(box, "A")


    def test_invalid_ratios_raise_error(self):
        box = Box3D(0, 100, 0, 50, 0, 80)

        with self.assertRaises(ValueError):
            get_random_split_position(box, "X", 0.7, 0.3)


if __name__ == "__main__":
    unittest.main()
