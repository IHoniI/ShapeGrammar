import random

from core.grammar_node import GrammarNode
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

def get_longest_axis(box):
    X = box.width
    Y = box.depth
    Z = box.height
    if Y > X and Y > Z:
        out = "Y"
    elif Z > X and Z > Y:
        out = "Z"
    else:
        out = "X"
    return out


def get_random_split_position(
    box,
    axis,
    min_dimension=15,
    min_ratio=0.35,
    max_ratio=0.65
):
    if axis == "X":
        min_value = box.min_x
        max_value = box.max_x
    elif axis == "Y":
        min_value = box.min_y
        max_value = box.max_y
    elif axis == "Z":
        min_value = box.min_z
        max_value = box.max_z
    else:
        raise ValueError("Invalid axis. Choose X, Y or Z.")

    if min_dimension <= 0:
        raise ValueError("min_dimension must be positive.")

    if not (0 < min_ratio < max_ratio < 1):
        raise ValueError("Invalid split ratios.")

    dimension = max_value - min_value

    # Zakres wynikający z proporcji podziału
    ratio_lower = min_value + dimension * min_ratio
    ratio_upper = min_value + dimension * max_ratio

    # Zakres gwarantujący minimalny wymiar obu części
    dimension_lower = min_value + min_dimension
    dimension_upper = max_value - min_dimension

    # Część wspólna obu zakresów
    lower_bound = max(ratio_lower, dimension_lower)
    upper_bound = min(ratio_upper, dimension_upper)

    if lower_bound > upper_bound:
        return None

    return random.uniform(lower_bound, upper_bound)


def subdivide(node, current_depth, max_depth, min_dimension=15):

    if current_depth >= max_depth:
        return

    box = node.scope.box

    # Wszystkie wymiary muszą spełniać minimum
    if (
        box.width < min_dimension
        or box.depth < min_dimension
        or box.height < min_dimension
    ):
        return

    axis = get_longest_axis(box)

    position = get_random_split_position(
        box,
        axis,
        min_dimension=min_dimension
    )

    # Nie można wykonać poprawnego podziału
    if position is None:
        return

    if axis == "X":
        first, second = split_x(node.scope, position)
    elif axis == "Y":
        first, second = split_y(node.scope, position)
    else:
        first, second = split_z(node.scope, position)

    child1 = GrammarNode(first)
    child2 = GrammarNode(second)

    node.add_child(child1)
    node.add_child(child2)

    subdivide(child1, current_depth + 1, max_depth, min_dimension)
    subdivide(child2, current_depth + 1, max_depth, min_dimension)


def split_n(scope, axis, number_of_parts, min_dimension=15):
    if axis not in ("X", "Y", "Z"):
        raise ValueError("Invalid axis.")

    if not isinstance(number_of_parts, int) or number_of_parts < 2:
        raise ValueError("number_of_parts must be at least 2.")

    if axis == "X":
        min_value = scope.box.min_x
        max_value = scope.box.max_x
    elif axis == "Y":
        min_value = scope.box.min_y
        max_value = scope.box.max_y
    else:
        min_value = scope.box.min_z
        max_value = scope.box.max_z

    dimension = max_value - min_value

    if dimension < number_of_parts * min_dimension:
        raise ValueError("Area is too small for this split.")

    step = dimension / number_of_parts
    scopes = []

    for i in range(number_of_parts):
        box = scope.box.copy()

        start = min_value + i * step
        end = min_value + (i + 1) * step

        if axis == "X":
            box.min_x = start
            box.max_x = end
        elif axis == "Y":
            box.min_y = start
            box.max_y = end
        else:
            box.min_z = start
            box.max_z = end

        scopes.append(Scope(box, scope.symbol))

    return scopes
