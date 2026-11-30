from core.grammar_node import GrammarNode
from core.symbols import NonTerminal


class GrammarEngine:
    def __init__(self, rule_set):
        self.rule_set = rule_set

    def expand_node(self, node):
        symbol = node.scope.symbol

        if not isinstance(symbol, NonTerminal):
            return

        rule = self.rule_set.get_random_rule(symbol)

        if rule is None:
            return

        for target in rule.targets:
            child_scope = type(node.scope)(
                node.scope.box.copy(),
                target
            )

            child_node = GrammarNode(child_scope)
            node.add_child(child_node)

    def expand_tree(self, root, max_depth):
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
