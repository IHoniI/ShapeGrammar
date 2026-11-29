
from core.scope import Scope


def split_x(scope, split_position):
    if split_position <= scope.box.min_x or split_position >= scope.box.max_x:
        raise ValueError("Split position outside valid X range")

    box1 = scope.box.copy()
    box1.max_x = split_position

    box2 = scope.box.copy()
    box2.min_x = split_position

    return Scope(box1, "SECTION"), Scope(box2, "SECTION")


def split_y(scope, split_position):
    if split_position <= scope.box.min_y or split_position >= scope.box.max_y:
        raise ValueError("Split position outside valid Y range")

    box1 = scope.box.copy()
    box1.max_y = split_position

    box2 = scope.box.copy()
    box2.min_y = split_position

    return Scope(box1, "SECTION"), Scope(box2, "SECTION")


def split_z(scope, split_position):
    if split_position <= scope.box.min_z or split_position >= scope.box.max_z:
        raise ValueError("Split position outside valid Z range")

    box1 = scope.box.copy()
    box1.max_z = split_position

    box2 = scope.box.copy()
    box2.min_z = split_position

    return Scope(box1, "SECTION"), Scope(box2, "SECTION")
