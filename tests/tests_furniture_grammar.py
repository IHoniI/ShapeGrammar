import unittest

from unittest.mock import patch

from core.box3d import Box3D
from core.scope import Scope
from core.grammar_node import GrammarNode
from core.grammar_engine import GrammarEngine

from core.symbols import (
    FURNITURE,
    CARCASS,
    INTERIOR,
    DRAWER_STACK,
    DOOR_MODULE,
    OPEN_MODULE,
    Terminal
)

from furniture.furniture_grammar import create_furniture_grammar


class TestFurnitureGrammar(unittest.TestCase):

    def setUp(self):
        self.rule_set = create_furniture_grammar()
        self.engine = GrammarEngine(
            self.rule_set,
            min_dimension=15
        )

        self.box = Box3D(
            0, 120,
            0, 50,
            0, 80
        )

    def test_grammar_contains_expected_rules(self):
        self.assertEqual(
            len(self.rule_set.get_rules_for(FURNITURE)),
            1
        )

        self.assertEqual(
            len(self.rule_set.get_rules_for(CARCASS)),
            1
        )

        self.assertEqual(
            len(self.rule_set.get_rules_for(INTERIOR)),
            5
        )

    def test_furniture_expands_to_carcass(self):
        root = GrammarNode(
            Scope(self.box, FURNITURE)
        )

        self.engine.expand_node(root)

        self.assertEqual(len(root.children), 1)
        self.assertIs(root.children[0].scope.symbol, CARCASS)

    def test_carcass_expands_to_interior(self):
        root = GrammarNode(
            Scope(self.box, CARCASS)
        )

        self.engine.expand_node(root)

        self.assertEqual(len(root.children), 1)
        self.assertIs(root.children[0].scope.symbol, INTERIOR)

    def test_interior_can_split_into_three_modules(self):
        root = GrammarNode(
            Scope(self.box, INTERIOR)
        )

        rules = self.rule_set.get_rules_for(INTERIOR)

        three_module_rule = next(
            rule for rule in rules
            if len(rule.targets) == 3
        )

        with patch.object(
            self.rule_set,
            "get_random_rule",
            return_value=three_module_rule
        ):
            self.engine.expand_node(root)

        self.assertEqual(len(root.children), 3)

        expected_symbols = [
            DRAWER_STACK,
            OPEN_MODULE,
            DOOR_MODULE
        ]

        actual_symbols = [
            child.scope.symbol
            for child in root.children
        ]

        self.assertEqual(actual_symbols, expected_symbols)

    def test_three_modules_preserve_total_volume(self):
        root = GrammarNode(
            Scope(self.box, INTERIOR)
        )

        rule = next(
            rule for rule in self.rule_set.get_rules_for(INTERIOR)
            if len(rule.targets) == 3
        )

        with patch.object(
            self.rule_set,
            "get_random_rule",
            return_value=rule
        ):
            self.engine.expand_node(root)

        total_volume = sum(
            child.scope.box.volume
            for child in root.children
        )

        self.assertAlmostEqual(
            total_volume,
            self.box.volume
        )

    def test_terminal_symbols_are_not_expanded(self):
        root = GrammarNode(
            Scope(self.box, DRAWER_STACK)
        )

        self.engine.expand_node(root)

        self.assertEqual(len(root.children), 0)

    def test_full_tree_expansion(self):
        root = GrammarNode(
            Scope(self.box, FURNITURE)
        )

        self.engine.expand_tree(
            root,
            max_depth=3
        )

        self.assertEqual(len(root.children), 1)

        carcass_node = root.children[0]
        self.assertIs(carcass_node.scope.symbol, CARCASS)

        self.assertEqual(len(carcass_node.children), 1)

        interior_node = carcass_node.children[0]
        self.assertIs(interior_node.scope.symbol, INTERIOR)

        self.assertGreaterEqual(
            len(interior_node.children),
            1
        )

        for child in interior_node.children:
            self.assertIsInstance(
                child.scope.symbol,
                Terminal
            )

    def test_vertical_split(self):
        root = GrammarNode(
            Scope(self.box, INTERIOR)
        )

        vertical_rule = next(
            rule for rule in self.rule_set.get_rules_for(INTERIOR)
            if rule.spatial_operation == "SPLIT_Z"
        )

        with patch.object(
            self.rule_set,
            "get_random_rule",
            return_value=vertical_rule
        ):
            self.engine.expand_node(root)

        self.assertEqual(len(root.children), 2)

        first = root.children[0].scope.box
        second = root.children[1].scope.box

        self.assertAlmostEqual(first.height, 40)
        self.assertAlmostEqual(second.height, 40)

        self.assertAlmostEqual(first.max_z, second.min_z)


if __name__ == "__main__":
    unittest.main()