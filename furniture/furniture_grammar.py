from core.production_rules import (
    ProductionRule,
    ProductionRuleSet
)

from core.symbols import (
    FURNITURE,
    CARCASS,
    INTERIOR,
    DRAWER_STACK,
    DOOR_MODULE,
    OPEN_MODULE
)


def create_furniture_grammar():

    rules = ProductionRuleSet()

    # Główny mebel -> korpus
    rules.add_rule(
        ProductionRule(
            source=FURNITURE,
            targets=[CARCASS]
        )
    )

    # Korpus -> wnętrze
    rules.add_rule(
        ProductionRule(
            source=CARCASS,
            targets=[INTERIOR]
        )
    )

    # Wariant 1: szuflady + drzwi
    rules.add_rule(
        ProductionRule(
            source=INTERIOR,
            targets=[DRAWER_STACK, DOOR_MODULE],
            spatial_operation="SPLIT_X",
            weight=3.0
        )
    )

    # Wariant 2: otwarta półka + szuflady
    rules.add_rule(
        ProductionRule(
            source=INTERIOR,
            targets=[OPEN_MODULE, DRAWER_STACK],
            spatial_operation="SPLIT_X",
            weight=2.0
        )
    )

    # Wariant 3: trzy moduły obok siebie
    rules.add_rule(
        ProductionRule(
            source=INTERIOR,
            targets=[
                DRAWER_STACK,
                OPEN_MODULE,
                DOOR_MODULE
            ],
            spatial_operation="SPLIT_X",
            weight=1.0
        )
    )

    # Wariant 4: dwa moduły jeden nad drugim
    rules.add_rule(
        ProductionRule(
            source=INTERIOR,
            targets=[OPEN_MODULE, DRAWER_STACK],
            spatial_operation="SPLIT_Z",
            weight=2.0
        )
    )

    # Wariant 5: cały mebel jako jeden moduł
    rules.add_rule(
        ProductionRule(
            source=INTERIOR,
            targets=[DRAWER_STACK],
            weight=1.0
        )
    )

    return rules