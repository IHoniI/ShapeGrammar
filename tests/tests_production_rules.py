
import unittest

from core.symbols import (
    NonTerminal,
    Terminal,
    FURNITURE,
    CARCASS,
    SECTION,
    DRAWER_STACK,
    DOOR_MODULE,
    OPEN_MODULE
)

from core.production_rules import ProductionRule, ProductionRuleSet


class TestProductionRule(unittest.TestCase):

    def test_create_valid_rule(self):
        rule = ProductionRule(FURNITURE, [CARCASS])

        self.assertIs(rule.source, FURNITURE)
        self.assertEqual(rule.targets, [CARCASS])

    def test_source_must_be_nonterminal(self):
        with self.assertRaises(TypeError):
            ProductionRule(DRAWER_STACK, [CARCASS])

    def test_targets_must_be_nonempty_list(self):
        with self.assertRaises(ValueError):
            ProductionRule(FURNITURE, [])

    def test_targets_must_be_list(self):
        with self.assertRaises(ValueError):
            ProductionRule(FURNITURE, CARCASS)

    def test_targets_must_be_valid_symbols(self):
        with self.assertRaises(TypeError):
            ProductionRule(FURNITURE, ["CARCASS"])

    def test_targets_are_copied(self):
        targets = [CARCASS]
        rule = ProductionRule(FURNITURE, targets)

        targets.append(SECTION)

        self.assertEqual(rule.targets, [CARCASS])


class TestProductionRuleSet(unittest.TestCase):

    def setUp(self):
        self.rule_set = ProductionRuleSet([
            ProductionRule(FURNITURE, [CARCASS]),
            ProductionRule(CARCASS, [SECTION]),
            ProductionRule(SECTION, [DRAWER_STACK]),
            ProductionRule(SECTION, [DOOR_MODULE]),
            ProductionRule(SECTION, [OPEN_MODULE])
        ])

    def test_add_rule(self):
        rule = ProductionRule(NonTerminal("TEST"), [Terminal("TEST_END")])

        self.rule_set.add_rule(rule)

        self.assertIn(rule, self.rule_set.rules)

    def test_add_invalid_rule(self):
        with self.assertRaises(TypeError):
            self.rule_set.add_rule("invalid")

    def test_get_rules_for_symbol(self):
        rules = self.rule_set.get_rules_for(SECTION)

        self.assertEqual(len(rules), 3)

        for rule in rules:
            self.assertEqual(rule.source.name, "SECTION")

    def test_get_rules_for_symbol_without_rules(self):
        symbol = NonTerminal("UNKNOWN")

        self.assertEqual(
            self.rule_set.get_rules_for(symbol),
            []
        )

    def test_terminal_has_no_rules(self):
        self.assertEqual(
            self.rule_set.get_rules_for(DRAWER_STACK),
            []
        )

    def test_get_random_rule(self):
        rule = self.rule_set.get_random_rule(SECTION)

        self.assertIsNotNone(rule)
        self.assertEqual(rule.source.name, "SECTION")

    def test_random_rule_without_matches(self):
        symbol = NonTerminal("UNKNOWN")

        self.assertIsNone(
            self.rule_set.get_random_rule(symbol)
        )


if __name__ == "__main__":
    unittest.main()
