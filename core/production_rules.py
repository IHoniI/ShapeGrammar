import random
import math
from numbers import Real

from core.symbols import NonTerminal, Terminal


class ProductionRule:
    VALID_OPERATIONS = {
        None,
        "SPLIT_LONGEST_AXIS",
        "SPLIT_X",
        "SPLIT_Y",
        "SPLIT_Z"
    }

    def __init__(
        self,
        source,
        targets,
        spatial_operation=None,
        weight=1.0,
        split_ratios=None
    ):
        if not isinstance(source, NonTerminal):
            raise TypeError("Source must be a NonTerminal.")

        if not isinstance(targets, list) or not targets:
            raise ValueError("Targets must be a non-empty list.")

        for target in targets:
            if not isinstance(target, (NonTerminal, Terminal)):
                raise TypeError("Invalid target symbol.")

        if spatial_operation not in self.VALID_OPERATIONS:
            raise ValueError("Invalid spatial operation.")

        if (
            isinstance(weight, bool)
            or not isinstance(weight, Real)
            or not math.isfinite(weight)
            or weight <= 0
        ):
            raise ValueError("Weight must be a positive finite number.")

        if split_ratios is not None:
            if not spatial_operation:
                raise ValueError("split_ratios requires a spatial_operation.")
            if len(split_ratios) != len(targets):
                raise ValueError("Length of split_ratios must match the number of targets.")
            if any(not isinstance(r, (int, float)) or not math.isfinite(r) or r <= 0 for r in split_ratios):
                raise ValueError("Ratios must be positive finite numbers.")

        self.source = source
        self.targets = targets.copy()
        self.spatial_operation = spatial_operation
        self.weight = float(weight)
        self.split_ratios = split_ratios


class ProductionRuleSet:
    def __init__(self, rules=None):
        self.rules = []

        if rules is not None:
            for rule in rules:
                self.add_rule(rule)

    def add_rule(self, rule):
        if not isinstance(rule, ProductionRule):
            raise TypeError("Expected a ProductionRule.")

        self.rules.append(rule)

    def get_rules_for(self, symbol):
        if not isinstance(symbol, NonTerminal):
            return []

        return [
            rule for rule in self.rules
            if rule.source.name == symbol.name
        ]

    def get_random_rule(self, symbol, rng=None):
        matching_rules = self.get_rules_for(symbol)

        if not matching_rules:
            return None

        if rng is None:
            rng = random

        return rng.choices(
            matching_rules,
            weights=[rule.weight for rule in matching_rules],
            k=1
        )[0]