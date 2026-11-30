from core.symbols import NonTerminal, Terminal


class ProductionRule:
    def __init__(self, source, targets):
        if not isinstance(source, NonTerminal):
            raise TypeError("Source must be a NonTerminal.")

        if not isinstance(targets, list) or not targets:
            raise ValueError("Targets must be a non-empty list.")

        for target in targets:
            if not isinstance(target, (NonTerminal, Terminal)):
                raise TypeError(
                    "Every target must be a NonTerminal or Terminal."
                )

        self.source = source
        self.targets = targets.copy()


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

    def get_random_rule(self, symbol):
        import random

        matching_rules = self.get_rules_for(symbol)

        if not matching_rules:
            return None

        return random.choice(matching_rules)
