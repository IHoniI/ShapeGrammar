class NonTerminal:
    def __init__(self, name):
        self.name = name

class Terminal:
    def __init__(self, name):
        self.name = name

# Non-terminale
FURNITURE = NonTerminal("FURNITURE")
CARCASS = NonTerminal("CARCASS")
INTERIOR = NonTerminal("INTERIOR")
SECTION = NonTerminal("SECTION")

# Terminale
DRAWER_STACK = Terminal("DRAWER_STACK")
DOOR_MODULE = Terminal("DOOR_MODULE")
OPEN_MODULE = Terminal("OPEN_MODULE")