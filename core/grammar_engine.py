
from core.grammar_node import GrammarNode
from core.scope import Scope
from core.symbols import NonTerminal

from core.grammar import (
    get_longest_axis,
    get_random_split_position,
    split_x,
    split_y,
    split_z, split_n
)


class GrammarEngine:
    def __init__(self, rule_set, min_dimension=15):
        if min_dimension <= 0:
            raise ValueError("min_dimension must be positive.")

        self.rule_set = rule_set
        self.min_dimension = min_dimension

    def expand_node(self, node):
        symbol = node.scope.symbol

        # Terminali nie rozwijamy
        if not isinstance(symbol, NonTerminal):
            return

        # Nie rozwijamy ponownie już rozwiniętego węzła
        if node.children:
            return

        rule = self.rule_set.get_random_rule(symbol)

        if rule is None:
            return

        parent_box = node.scope.box

        if rule.spatial_operation is None:
            boxes = [
                parent_box.copy()
                for _ in rule.targets
            ]


        elif rule.spatial_operation == "SPLIT_LONGEST_AXIS":

            axis = get_longest_axis(parent_box)

            scopes = split_n(

                node.scope,

                axis,

                number_of_parts=len(rule.targets),

                min_dimension=self.min_dimension

            )

            if scopes is None:
                return

            boxes = [scope.box for scope in scopes]


        else:

            raise ValueError("Unsupported spatial operation.")

        for target, box in zip(rule.targets, boxes):
            child_scope = Scope(box, target)

            child_node = GrammarNode(child_scope)

            node.add_child(child_node)

    def expand_tree(self, root, max_depth):
        if not isinstance(max_depth, int) or max_depth < 0:
            raise ValueError("max_depth must be a non-negative integer.")

        self._expand_recursive(root, 0, max_depth)

    def _expand_recursive(self, node, current_depth, max_depth):
        if current_depth >= max_depth:
            return

        self.expand_node(node)

        for child in node.children:
            self._expand_recursive(
                child,
                current_depth + 1,
                max_depth
            )
