
import unittest

from core.box3d import Box3D
from core.scope import Scope
from core.grammar import split_n


class TestSplitN(unittest.TestCase):

    def setUp(self):
        self.scope = Scope(
            Box3D(0, 120, 0, 90, 0, 75),
            "INTERIOR"
        )

    def test_split_into_three_parts(self):
        scopes = split_n(self.scope, "X", 3, 15)

        self.assertEqual(len(scopes), 3)

        for scope in scopes:
            self.assertAlmostEqual(scope.box.width, 40)

    def test_split_into_four_parts(self):
        scopes = split_n(self.scope, "Y", 4, 15)

        self.assertEqual(len(scopes), 4)

        for scope in scopes:
            self.assertAlmostEqual(scope.box.depth, 22.5)

    def test_parts_cover_original_area(self):
        scopes = split_n(self.scope, "X", 3, 15)

        total_volume = sum(
            scope.box.volume for scope in scopes
        )

        self.assertAlmostEqual(
            total_volume,
            self.scope.box.volume
        )

    def test_invalid_axis(self):
        with self.assertRaises(ValueError):
            split_n(self.scope, "A", 3, 15)

    def test_too_many_parts(self):

        result = split_n(self.scope, "Z", 6, 15)
        self.assertIsNone(result)

    def test_invalid_number_of_parts(self):
        with self.assertRaises(ValueError):
            split_n(self.scope, "X", 1, 15)

    def test_too_small_area_returns_none(self):
        scope = Scope(
            Box3D(0, 20, 0, 20, 0, 20),
            "SECTION"
        )

        result = split_n(
            scope,
            "X",
            number_of_parts=2,
            min_dimension=15
        )

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
