
from core.box3d import Box3D
from core.scope import Scope
from core.grammar_node import GrammarNode

from core.symbols import (
    FURNITURE,
    CARCASS,
    INTERIOR,
    SECTION,
    DRAWER_STACK,
    DOOR_MODULE,
    OPEN_MODULE
)

from core.production_rules import ProductionRule, ProductionRuleSet
from core.grammar_engine import GrammarEngine


def create_grammar():
    rules = ProductionRuleSet([
        ProductionRule(FURNITURE, [CARCASS]),
        ProductionRule(CARCASS, [INTERIOR]),

        ProductionRule(
            INTERIOR,
            [SECTION, SECTION],
            spatial_operation="SPLIT_LONGEST_AXIS"
        ),

        ProductionRule(
            SECTION,
            [DRAWER_STACK],
            weight=5
        ),

        ProductionRule(
            SECTION,
            [DOOR_MODULE],
            weight=3
        ),

        ProductionRule(
            SECTION,
            [OPEN_MODULE],
            weight=2
        )
    ])

    return rules


def main():
    box = Box3D(
        -50, 50,
        -50, 50,
        0, 100
    )

    root = GrammarNode(Scope(box, FURNITURE))

    engine = GrammarEngine(
        create_grammar(),
        min_dimension=15
    )

    engine.expand_tree(root, max_depth=4)

    return root


if __name__ == "__main__":
    tree = main()
    print(tree)
