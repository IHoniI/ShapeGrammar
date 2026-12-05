
import unittest
from unittest.mock import patch

from core.box3d import Box3D
from core.scope import Scope
from core.grammar_node import GrammarNode

from core.symbols import (
    NonTerminal,
    FURNITURE,
    CARCASS,
    INTERIOR,
    SECTION,
    DRAWER_STACK,
    DOOR_MODULE
)

from core.production_rules import ProductionRule, ProductionRuleSet
from core.grammar_engine import GrammarEngine


class TestProductionRules(unittest.TestCase):

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            ProductionRule(FURNITURE, [CARCASS], weight=0)

    def test_invalid_spatial_operation(self):
        with self.assertRaises(ValueError):
            ProductionRule(
                FURNITURE,
                [CARCASS],
                spatial_operation="UNKNOWN"
            )


    def test_weighted_rule_selection(self):
        rule1 = ProductionRule(SECTION, [DRAWER_STACK], weight=5)
        rule2 = ProductionRule(SECTION, [DOOR_MODULE], weight=3)

        rule_set = ProductionRuleSet([rule1, rule2])

        with patch(
            "core.production_rules.random.choices",
            return_value=[rule2]
        ) as mocked_choices:

            result = rule_set.get_random_rule(SECTION)

            self.assertIs(result, rule2)

            mocked_choices.assert_called_once_with(
                [rule1, rule2],
                weights=[5.0, 3.0],
                k=1
            )


class TestGrammarEngine(unittest.TestCase):

    def setUp(self):
        self.box = Box3D(
            0, 120,
            0, 90,
            0, 75
        )

    def create_root(self, symbol=FURNITURE):
        return GrammarNode(
            Scope(self.box.copy(), symbol)
        )

    def test_symbolic_expansion(self):
        rules = ProductionRuleSet([
            ProductionRule(FURNITURE, [CARCASS])
        ])

        engine = GrammarEngine(rules)
        root = self.create_root()

        engine.expand_node(root)

        self.assertEqual(len(root.children), 1)
        self.assertIs(root.children[0].scope.symbol, CARCASS)

    def test_terminal_is_not_expanded(self):
        root = self.create_root(DRAWER_STACK)

        engine = GrammarEngine(ProductionRuleSet([]))
        engine.expand_node(root)

        self.assertEqual(len(root.children), 0)

    def test_missing_rule(self):
        root = self.create_root(NonTerminal("UNKNOWN"))

        engine = GrammarEngine(ProductionRuleSet([]))
        engine.expand_node(root)

        self.assertEqual(len(root.children), 0)

    def test_spatial_split(self):
        rules = ProductionRuleSet([
            ProductionRule(
                INTERIOR,
                [SECTION, SECTION],
                spatial_operation="SPLIT_LONGEST_AXIS"
            )
        ])

        engine = GrammarEngine(rules)
        root = self.create_root(INTERIOR)

        engine.expand_node(root)

        self.assertEqual(len(root.children), 2)

        first = root.children[0].scope.box
        second = root.children[1].scope.box

        self.assertAlmostEqual(first.volume + second.volume,
                               root.scope.box.volume)

        self.assertAlmostEqual(first.max_x, second.min_x)

        self.assertGreaterEqual(first.width, 15)
        self.assertGreaterEqual(second.width, 15)

    def test_spatial_split_preserves_other_dimensions(self):
        rules = ProductionRuleSet([
            ProductionRule(
                INTERIOR,
                [SECTION, SECTION],
                spatial_operation="SPLIT_LONGEST_AXIS"
            )
        ])

        engine = GrammarEngine(rules)
        root = self.create_root(INTERIOR)

        engine.expand_node(root)

        for child in root.children:
            box = child.scope.box

            self.assertEqual(box.depth, root.scope.box.depth)
            self.assertEqual(box.height, root.scope.box.height)

    def test_small_box_is_not_split(self):
        small_box = Box3D(0, 20, 0, 25, 0, 29)
        root = GrammarNode(Scope(small_box, INTERIOR))

        rules = ProductionRuleSet([
            ProductionRule(
                INTERIOR,
                [SECTION, SECTION],
                spatial_operation="SPLIT_LONGEST_AXIS"
            )
        ])

        engine = GrammarEngine(rules)
        engine.expand_node(root)

        self.assertEqual(len(root.children), 0)

    def test_expand_tree_respects_depth(self):
        rules = ProductionRuleSet([
            ProductionRule(FURNITURE, [CARCASS]),
            ProductionRule(CARCASS, [INTERIOR])
        ])

        engine = GrammarEngine(rules)
        root = self.create_root()

        engine.expand_tree(root, max_depth=1)

        self.assertEqual(len(root.children), 1)
        self.assertEqual(len(root.children[0].children), 0)

    def test_negative_max_depth(self):
        engine = GrammarEngine(ProductionRuleSet([]))
        root = self.create_root()

        with self.assertRaises(ValueError):
            engine.expand_tree(root, max_depth=-1)

    def test_node_is_not_expanded_twice(self):
        rules = ProductionRuleSet([
            ProductionRule(FURNITURE, [CARCASS])
        ])

        engine = GrammarEngine(rules)
        root = self.create_root()

        engine.expand_node(root)
        engine.expand_node(root)

        self.assertEqual(len(root.children), 1)

    def test_same_seed_produces_same_rule_sequence(self):
        from furniture.furniture_grammar import create_furniture_grammar

        engine1 = GrammarEngine(
            create_furniture_grammar(),
            random_seed=123
        )

        engine2 = GrammarEngine(
            create_furniture_grammar(),
            random_seed=123
        )

        symbols = [INTERIOR] * 20

        results1 = [
            engine1.rule_set.get_random_rule(
                symbol,
                rng=engine1.random
            ).targets
            for symbol in symbols
        ]

        results2 = [
            engine2.rule_set.get_random_rule(
                symbol,
                rng=engine2.random
            ).targets
            for symbol in symbols
        ]

        self.assertEqual(
            [[s.name for s in targets] for targets in results1],
            [[s.name for s in targets] for targets in results2]
        )


if __name__ == "__main__":
    unittest.main()
