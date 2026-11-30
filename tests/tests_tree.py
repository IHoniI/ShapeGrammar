
import unittest

from main import first_tree


class TestFirstTree(unittest.TestCase):

    def test_root_has_two_children(self):
        root = first_tree()

        self.assertEqual(len(root.children), 2)

    def test_root_symbol(self):
        root = first_tree()

        self.assertEqual(root.scope.symbol, "INTERIOR")

    def test_children_symbols(self):
        root = first_tree()

        for child in root.children:
            self.assertEqual(child.scope.symbol, "SECTION")

    def test_children_split_coordinates(self):
        root = first_tree()

        left, right = root.children

        self.assertEqual(left.scope.box.min_x, -50)
        self.assertEqual(left.scope.box.max_x, 25)

        self.assertEqual(right.scope.box.min_x, 25)
        self.assertEqual(right.scope.box.max_x, 50)


if __name__ == "__main__":
    unittest.main()
