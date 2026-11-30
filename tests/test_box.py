
import unittest

from core.box3d import Box3D


class TestBox3D(unittest.TestCase):

    def setUp(self):
        self.box = Box3D(0, 100, 0, 50, 0, 80)

    # Tests for dimensions

    def test_width(self):
        self.assertEqual(self.box.width, 100)

    def test_depth(self):
        self.assertEqual(self.box.depth, 50)

    def test_height(self):
        self.assertEqual(self.box.height, 80)

    # Tests for validation

    def test_valid_box(self):
        self.assertTrue(self.box.is_valid())

    def test_valid_box_with_negative_coordinates(self):
        box = Box3D(-50, 50, -20, 20, -10, 10)
        self.assertTrue(box.is_valid())

    def test_invalid_box_when_max_x_is_smaller_than_min_x(self):
        box = Box3D(10, 5, 0, 20, 0, 30)
        self.assertFalse(box.is_valid())

    def test_invalid_box_when_max_y_is_smaller_than_min_y(self):
        box = Box3D(0, 10, 20, 10, 0, 30)
        self.assertFalse(box.is_valid())

    def test_invalid_box_when_max_z_is_smaller_than_min_z(self):
        box = Box3D(0, 10, 0, 20, 30, 10)
        self.assertFalse(box.is_valid())

    def test_invalid_box_with_zero_width(self):
        box = Box3D(0, 0, 0, 20, 0, 30)
        self.assertFalse(box.is_valid())

    def test_invalid_box_with_zero_depth(self):
        box = Box3D(0, 10, 5, 5, 0, 30)
        self.assertFalse(box.is_valid())

    def test_invalid_box_with_zero_height(self):
        box = Box3D(0, 10, 0, 20, 5, 5)
        self.assertFalse(box.is_valid())

    # Tests for volume

    def test_volume(self):
        self.assertEqual(self.box.volume, 400000)


if __name__ == "__main__":
    unittest.main()
