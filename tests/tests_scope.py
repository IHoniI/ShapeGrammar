import unittest

from core.box3d import Box3D
from core.scope import Scope


class TestScope(unittest.TestCase):

    def setUp(self):
        self.box = Box3D(0, 100, 0, 50, 0, 80)
        self.scope = Scope(self.box, "INTERIOR")

    def test_scope_stores_box(self):
        self.assertIs(self.scope.box, self.box)

    def test_scope_stores_symbol(self):
        self.assertEqual(self.scope.symbol, "INTERIOR")

    def test_scope_accepts_different_symbols(self):
        scope = Scope(self.box, "SECTION")
        self.assertEqual(scope.symbol, "SECTION")


if __name__ == "__main__":
    unittest.main()
