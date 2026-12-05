import unittest

from core.box3d import Box3D
from core.scope import Scope
from core.grammar_node import GrammarNode
from core.symbols import FURNITURE, CARCASS, INTERIOR, DRAWER_STACK, DOOR_MODULE
from core.production_rules import ProductionRule, ProductionRuleSet
from core.grammar_engine import GrammarEngine


class TestStage4Features(unittest.TestCase):
    def setUp(self):
        self.rules = ProductionRuleSet([
            ProductionRule(FURNITURE, [CARCASS]),
            ProductionRule(CARCASS, [INTERIOR]),
            # Wnętrze na szuflady i moduł drzwiowy (30:70 wzdłuż osi X)
            ProductionRule(
                INTERIOR,
                [DRAWER_STACK, DOOR_MODULE],
                spatial_operation="SPLIT_X",
                split_ratios=[3, 7]
            )
        ])

        self.initial_box = Box3D(0, 100, 0, 50, 0, 80)

    def test_engine_applies_split_ratios(self):
        engine = GrammarEngine(self.rules, min_dimension=10)
        root = GrammarNode(Scope(self.initial_box, FURNITURE))

        engine.expand_tree(root, max_depth=3)

        # Nawigacja: root(FURNITURE) -> CARCASS -> INTERIOR -> (DRAWER_STACK, DOOR_MODULE)
        carcass = root.children[0]
        interior = carcass.children[0]

        self.assertEqual(len(interior.children), 2)
        drawer, door = interior.children

        self.assertEqual(drawer.scope.symbol, DRAWER_STACK)
        self.assertEqual(door.scope.symbol, DOOR_MODULE)

        # Test podziału z proporcji [3, 7] na szerokości 100
        # Drawer stack (30%) powinen mieć X od 0 do 30
        self.assertAlmostEqual(drawer.scope.box.min_x, 0)
        self.assertAlmostEqual(drawer.scope.box.max_x, 30)

        # Door module (70%) powinien mieć X od 30 do 100
        self.assertAlmostEqual(door.scope.box.min_x, 30)
        self.assertAlmostEqual(door.scope.box.max_x, 100)

    def test_random_seed_reproducibility(self):
        # Symulacja reguł z wieloma wariantami, aby sprawdzić czy seed wymusza to samo losowanie
        furniture_rules = ProductionRuleSet([
            ProductionRule(FURNITURE, [CARCASS]),
            ProductionRule(CARCASS, [INTERIOR]),
            ProductionRule(INTERIOR, [DRAWER_STACK], weight=1.0),
            ProductionRule(INTERIOR, [DOOR_MODULE], weight=1.0)
        ])

        # Odpalenie pierwszego silnika
        engine1 = GrammarEngine(furniture_rules, random_seed=42)
        root1 = GrammarNode(Scope(self.initial_box.copy(), FURNITURE))
        engine1.expand_tree(root1, max_depth=3)

        # Odpalenie drugiego silnika z TYM SAMYM seedem
        engine2 = GrammarEngine(furniture_rules, random_seed=42)
        root2 = GrammarNode(Scope(self.initial_box.copy(), FURNITURE))
        engine2.expand_tree(root2, max_depth=3)

        # Pobranie symboli liści
        symbol1 = root1.children[0].children[0].children[0].scope.symbol.name
        symbol2 = root2.children[0].children[0].children[0].scope.symbol.name

        self.assertEqual(symbol1, symbol2)


if __name__ == "__main__":
    unittest.main()