
import unittest

from core.box3d import Box3D
from core.scope import Scope
from core.grammar_node import GrammarNode
from core.grammar import subdivide


class TestSubdivide(unittest.TestCase):

    def create_root(self):
        box = Box3D(
            0, 120,
            0, 90,
            0, 75
        )
        scope = Scope(box, "INTERIOR")
        return GrammarNode(scope)

    def get_all_nodes(self, root):
        nodes = [root]

        for child in root.children:
            nodes.extend(self.get_all_nodes(child))

        return nodes

    def get_depth(self, node):
        if not node.children:
            return 0

        return 1 + max(
            self.get_depth(child)
            for child in node.children
        )

    def test_subdivide_creates_children(self):
        root = self.create_root()

        subdivide(root, 0, 1, 15)

        self.assertEqual(len(root.children), 2)

    def test_max_depth_is_respected(self):
        root = self.create_root()

        subdivide(root, 0, 3, 15)

        self.assertLessEqual(self.get_depth(root), 3)

    def test_nodes_have_zero_or_two_children(self):
        root = self.create_root()

        subdivide(root, 0, 3, 15)

        for node in self.get_all_nodes(root):
            self.assertIn(len(node.children), [0, 2])

    def test_all_dimensions_respect_minimum(self):
        root = self.create_root()

        subdivide(root, 0, 3, 15)

        for node in self.get_all_nodes(root):
            box = node.scope.box

            self.assertGreaterEqual(box.width, 15)
            self.assertGreaterEqual(box.depth, 15)
            self.assertGreaterEqual(box.height, 15)

    def test_small_box_is_not_subdivided(self):
        box = Box3D(0, 20, 0, 25, 0, 29)
        scope = Scope(box, "INTERIOR")
        root = GrammarNode(scope)

        subdivide(root, 0, 3, 15)

        self.assertEqual(len(root.children), 0)

    def test_original_box_is_not_modified(self):
        root = self.create_root()

        original_box = root.scope.box.copy()

        subdivide(root, 0, 2, 15)

        self.assertEqual(root.scope.box.min_x, original_box.min_x)
        self.assertEqual(root.scope.box.max_x, original_box.max_x)
        self.assertEqual(root.scope.box.min_y, original_box.min_y)
        self.assertEqual(root.scope.box.max_y, original_box.max_y)
        self.assertEqual(root.scope.box.min_z, original_box.min_z)
        self.assertEqual(root.scope.box.max_z, original_box.max_z)

    def test_max_depth_zero_does_not_subdivide(self):
        root = self.create_root()

        subdivide(root, 0, 0, 15)

        self.assertEqual(len(root.children), 0)


if __name__ == "__main__":
    unittest.main()
