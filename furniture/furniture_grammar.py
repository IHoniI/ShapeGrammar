from core.production_rules import ProductionRule, ProductionRuleSet
from core.symbols import (
    FURNITURE, CARCASS, INTERIOR, SECTION,
    DRAWER_STACK, DOOR_MODULE, OPEN_MODULE,
    DRAWER_FRONT, DOOR_FRONT, SHELF_SPACE, EMPTY_SPACE
)


def create_furniture_grammar():
    rules = ProductionRuleSet()

    rules.add_rule(ProductionRule(source=FURNITURE, targets=[CARCASS]))
    rules.add_rule(ProductionRule(source=CARCASS, targets=[INTERIOR]))

    # --- REKURENCYJNE PODZIAŁY WNĘTRZA (Siatka nieregularna) ---

    # Wnętrze dzieli się na 3 główne pionowe kolumny o różnych proporcjach
    rules.add_rule(ProductionRule(
        source=INTERIOR,
        targets=[SECTION, SECTION, SECTION],
        spatial_operation="SPLIT_X",
        weight=4.0,
        split_ratios=[0.25, 0.45, 0.3]
    ))

    # Wnętrze dzieli się na 2 pionowe kolumny
    rules.add_rule(ProductionRule(
        source=INTERIOR,
        targets=[SECTION, SECTION],
        spatial_operation="SPLIT_X",
        weight=3.0,
        split_ratios=[0.6, 0.4]
    ))

    # --- ZAMIANA SEKCJI ---
    # Sekcja może się dalej podzielić poziomo (Z) na dwie mniejsze sekcje (tworząc nieregularną siatkę!)
    rules.add_rule(ProductionRule(
        source=SECTION,
        targets=[SECTION, SECTION],
        spatial_operation="SPLIT_Z",
        weight=2.0,
        split_ratios=[0.4, 0.6]
    ))

    # Konkretne przypisania modułów do sekcji
    rules.add_rule(ProductionRule(source=SECTION, targets=[DRAWER_STACK], weight=4.0))
    rules.add_rule(ProductionRule(source=SECTION, targets=[DOOR_MODULE], weight=3.0))
    rules.add_rule(ProductionRule(source=SECTION, targets=[OPEN_MODULE], weight=2.0))
    rules.add_rule(ProductionRule(source=SECTION, targets=[EMPTY_SPACE], weight=1.0))  # Szansa na wnękę

    # --- WYPEŁNIANIE MODUŁÓW (Terminale) ---
    # Szuflady (4 równe)
    rules.add_rule(ProductionRule(
        source=DRAWER_STACK,
        targets=[DRAWER_FRONT, DRAWER_FRONT, DRAWER_FRONT, DRAWER_FRONT],
        spatial_operation="SPLIT_Z",
        weight=3.0
    ))
    # Szuflady (3 równe)
    rules.add_rule(ProductionRule(
        source=DRAWER_STACK,
        targets=[DRAWER_FRONT, DRAWER_FRONT, DRAWER_FRONT],
        spatial_operation="SPLIT_Z",
        weight=2.0
    ))
    # Szuflady (2 równe - głębokie)
    rules.add_rule(ProductionRule(
        source=DRAWER_STACK,
        targets=[DRAWER_FRONT, DRAWER_FRONT],
        spatial_operation="SPLIT_Z",
        weight=1.0
    ))

    rules.add_rule(ProductionRule(
        source=OPEN_MODULE,
        targets=[SHELF_SPACE, SHELF_SPACE],
        spatial_operation="SPLIT_Z",
        weight=2.0
    ))

    rules.add_rule(ProductionRule(
        source=OPEN_MODULE,
        targets=[SHELF_SPACE, SHELF_SPACE, SHELF_SPACE],
        spatial_operation="SPLIT_Z",
        weight=1.0
    ))

    rules.add_rule(ProductionRule(source=DOOR_MODULE, targets=[DOOR_FRONT], weight=1.0))

    return rules