from core.production_rules import ProductionRule, ProductionRuleSet
from core.symbols import (
    FURNITURE, CARCASS, INTERIOR, SECTION,
    DRAWER_STACK, DOOR_MODULE, OPEN_MODULE,
    DRAWER_FRONT, DOOR_FRONT, SHELF_SPACE, EMPTY_SPACE
)


def create_furniture_grammar():
    rules = ProductionRuleSet()

    # Mebel -> Korpus -> Wnętrze
    rules.add_rule(ProductionRule(source=FURNITURE, targets=[CARCASS]))
    rules.add_rule(ProductionRule(source=CARCASS, targets=[INTERIOR]))

    # --- PODZIAŁ WNĘTRZA (Podstawowa topologia) ---

    # 3 kolumny pionowe (asymetryczne)
    rules.add_rule(ProductionRule(
        source=INTERIOR,
        targets=[SECTION, SECTION, SECTION],
        spatial_operation="SPLIT_X", weight=4.0, split_ratios=[0.25, 0.45, 0.3]
    ))

    # 2 kolumny pionowe (asymetryczne)
    rules.add_rule(ProductionRule(
        source=INTERIOR,
        targets=[SECTION, SECTION],
        spatial_operation="SPLIT_X", weight=3.0, split_ratios=[0.6, 0.4]
    ))

    # NOWOŚĆ: 2 rzędy poziome (jeden nad drugim)
    rules.add_rule(ProductionRule(
        source=INTERIOR,
        targets=[SECTION, SECTION],
        spatial_operation="SPLIT_Z", weight=2.0, split_ratios=[0.3, 0.7]
    ))

    # --- ZAMIANA SEKCJI (Zwiększanie złożoności) ---

    # Sekcja może się dalej dzielić poziomo na 2 mniejsze
    rules.add_rule(ProductionRule(
        source=SECTION, targets=[SECTION, SECTION],
        spatial_operation="SPLIT_Z", weight=2.0, split_ratios=[0.5, 0.5]
    ))

    # Sekcja może się podzielić w poziomie, ale asymetrycznie (np. mała przestrzeń na dole, duża na górze)
    rules.add_rule(ProductionRule(
        source=SECTION, targets=[SECTION, SECTION],
        spatial_operation="SPLIT_Z", weight=1.5, split_ratios=[0.25, 0.75]
    ))

    # Sekcja może się dalej dzielić pionowo (szczegółowy podział kolumny)
    rules.add_rule(ProductionRule(
        source=SECTION, targets=[SECTION, SECTION],
        spatial_operation="SPLIT_X", weight=1.0, split_ratios=[0.5, 0.5]
    ))

    # Konkretne przypisania modułów do ostatecznych sekcji
    rules.add_rule(ProductionRule(source=SECTION, targets=[DRAWER_STACK], weight=5.0))
    rules.add_rule(ProductionRule(source=SECTION, targets=[DOOR_MODULE], weight=3.0))
    rules.add_rule(ProductionRule(source=SECTION, targets=[OPEN_MODULE], weight=2.0))
    rules.add_rule(ProductionRule(source=SECTION, targets=[EMPTY_SPACE], weight=1.0))  # Przebicie na wylot

    # --- WYPEŁNIANIE MODUŁÓW (Terminale) ---

    # Stos szuflad: 4 szuflady o równej wysokości
    rules.add_rule(ProductionRule(
        source=DRAWER_STACK,
        targets=[DRAWER_FRONT, DRAWER_FRONT, DRAWER_FRONT, DRAWER_FRONT],
        spatial_operation="SPLIT_Z", weight=3.0
    ))

    # Stos szuflad: 3 szuflady (najniższa największa)
    rules.add_rule(ProductionRule(
        source=DRAWER_STACK,
        targets=[DRAWER_FRONT, DRAWER_FRONT, DRAWER_FRONT],
        spatial_operation="SPLIT_Z", weight=2.0, split_ratios=[0.4, 0.3, 0.3]
    ))

    # Stos szuflad: 2 głębokie szuflady (równe)
    rules.add_rule(ProductionRule(
        source=DRAWER_STACK,
        targets=[DRAWER_FRONT, DRAWER_FRONT],
        spatial_operation="SPLIT_Z", weight=1.0
    ))

    # Stos szuflad: 1 ogromna szuflada
    rules.add_rule(ProductionRule(
        source=DRAWER_STACK, targets=[DRAWER_FRONT], weight=0.5
    ))

    # Półki otwarte: asymetryczne 2 przestrzenie
    rules.add_rule(ProductionRule(
        source=OPEN_MODULE, targets=[SHELF_SPACE, SHELF_SPACE],
        spatial_operation="SPLIT_Z", weight=2.0, split_ratios=[0.6, 0.4]
    ))

    # Półki otwarte: równe 3 przestrzenie
    rules.add_rule(ProductionRule(
        source=OPEN_MODULE, targets=[SHELF_SPACE, SHELF_SPACE, SHELF_SPACE],
        spatial_operation="SPLIT_Z", weight=1.0
    ))

    # Szafka z drzwiami - po prostu pojedynczy element wypełniający sekcję
    rules.add_rule(ProductionRule(source=DOOR_MODULE, targets=[DOOR_FRONT], weight=1.0))

    return rules