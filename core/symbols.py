class NonTerminal:
    def __init__(self, name):
        self.name = name

class Terminal:
    def __init__(self, name):
        self.name = name

FURNITURE = NonTerminal("FURNITURE")
CARCASS = NonTerminal("CARCASS")
INTERIOR = NonTerminal("INTERIOR")
SECTION = NonTerminal("SECTION")

DRAWER_STACK = NonTerminal("DRAWER_STACK")
DOOR_MODULE = NonTerminal("DOOR_MODULE")
OPEN_MODULE = NonTerminal("OPEN_MODULE")

DRAWER_FRONT = Terminal("DRAWER_FRONT")
DOOR_FRONT = Terminal("DOOR_FRONT")
SHELF_SPACE = Terminal("SHELF_SPACE")
EMPTY_SPACE = Terminal("EMPTY_SPACE")  # NOWOŚĆ: wnęka na wylot