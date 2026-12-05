import random
from core.grammar_node import GrammarNode
from core.scope import Scope
from core.symbols import NonTerminal
from core.grammar import get_longest_axis, split_n, split_by_ratios


class GrammarEngine:
    def __init__(self, rule_set, min_dimension=15, random_seed=None):
        if min_dimension <= 0:
            raise ValueError("min_dimension must be positive.")
        self.rule_set = rule_set
        self.min_dimension = min_dimension
        self.random = random.Random(random_seed)

    def expand_node(self, node):
        symbol = node.scope.symbol
        if not isinstance(symbol, NonTerminal) or node.children:
            return

        # Próbujemy znaleźć regułę. Jeśli reguła wymusza zbyt mały podział, próbujemy innej.
        matching_rules = self.rule_set.get_rules_for(symbol)
        if not matching_rules:
            return

        # Tasujemy reguły zgodnie z wagami i próbujemy zastosować pierwszą, która spełnia ograniczenia przestrzenne
        sampled_rules = self.random.choices(
            matching_rules,
            weights=[r.weight for r in matching_rules],
            k=len(matching_rules) * 3
        )

        applied = False
        for rule in sampled_rules:
            if applied: break

            parent_box = node.scope.box

            if rule.spatial_operation is None:
                boxes = [parent_box.copy() for _ in rule.targets]
            else:
                operation = rule.spatial_operation
                if operation == "SPLIT_LONGEST_AXIS":
                    axis = get_longest_axis(parent_box)
                elif operation == "SPLIT_X":
                    axis = "X"
                elif operation == "SPLIT_Y":
                    axis = "Y"
                elif operation == "SPLIT_Z":
                    axis = "Z"
                else:
                    raise ValueError("Unsupported spatial operation.")

                if rule.split_ratios:
                    scopes = split_by_ratios(node.scope, axis, rule.split_ratios, min_dimension=self.min_dimension)
                else:
                    scopes = split_n(node.scope, axis, number_of_parts=len(rule.targets),
                                     min_dimension=self.min_dimension)

                if scopes is None:
                    continue  # Ta reguła tworzy zbyt małe części. Próbujemy innej z wylosowanych.
                boxes = [scope.box for scope in scopes]

            for target, box in zip(rule.targets, boxes):
                node.add_child(GrammarNode(Scope(box, target)))
            applied = True

    def expand_tree(self, root, max_depth):
        if not isinstance(max_depth, int) or isinstance(max_depth, bool) or max_depth < 0:
            raise ValueError("max_depth must be a non-negative integer.")
        self._expand_recursive(root, 0, max_depth)

    def _expand_recursive(self, node, current_depth, max_depth):
        if current_depth >= max_depth:
            return
        self.expand_node(node)
        for child in node.children:
            self._expand_recursive(child, current_depth + 1, max_depth)