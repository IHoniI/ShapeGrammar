class GrammarNode:
    def __init__(self, scope):
        self.scope = scope
        self.children = []

    def add_child(self, child):
        if isinstance(child, GrammarNode):
            self.children.append(child)
        else:
            raise TypeError("Zła clasa")