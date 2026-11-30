
import unittest

from core.box3d import Box3D
from core.scope import Scope
from core.grammar_node import GrammarNode


class TestGrammarNode(unittest.TestCase):

    def setUp(self):
        self.box = Box3D(0, 100, 0, 50, 0, 80)
        self.scope = Scope(self.box, "INTERIOR")

    def test_node_stores_scope(self):
        node = GrammarNode(self.scope)

        self.assertIs(node.scope, self.scope)

    def test_node_has_empty_children(self):
        node = GrammarNode(self.scope)

        self.assertEqual(node.children, [])

    def test_nodes_have_independent_children(self):
        node1 = GrammarNode(self.scope)
        node2 = GrammarNode(self.scope)

        child_scope = Scope(self.box.copy(), "SECTION")
        child_node = GrammarNode(child_scope)

        node1.children.append(child_node)

        self.assertEqual(len(node1.children), 1)
        self.assertEqual(len(node2.children), 0)

    def test_can_add_multiple_children(self):
        node = GrammarNode(self.scope)

        child1 = GrammarNode(Scope(self.box.copy(), "SECTION"))
        child2 = GrammarNode(Scope(self.box.copy(), "SECTION"))

        node.children.append(child1)
        node.children.append(child2)

        self.assertEqual(len(node.children), 2)
        self.assertIs(node.children[0], child1)
        self.assertIs(node.children[1], child2)

    def test_add_child(self):
        parent = GrammarNode(self.scope)
        child = GrammarNode(Scope(self.box.copy(), "SECTION"))

        parent.add_child(child)

        self.assertEqual(len(parent.children), 1)
        self.assertIs(parent.children[0], child)

    def test_add_multiple_children(self):
        parent = GrammarNode(self.scope)

        child1 = GrammarNode(Scope(self.box.copy(), "SECTION"))
        child2 = GrammarNode(Scope(self.box.copy(), "SECTION"))

        parent.add_child(child1)
        parent.add_child(child2)

        self.assertEqual(len(parent.children), 2)

    def test_add_invalid_child_raises_type_error(self):
        parent = GrammarNode(self.scope)

        with self.assertRaises(TypeError):
            parent.add_child("not a GrammarNode")


if __name__ == "__main__":
    unittest.main()
