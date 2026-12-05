import math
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
    """
    Dzieli Scope na równe części wzdłuż wybranej osi.

    Zwraca:
        list[Scope] - jeśli podział jest możliwy,
        None - jeśli przestrzeń jest za mała.

    Raises:
        ValueError - jeśli argumenty są nieprawidłowe.
    """

    # Walidacja osi
    if axis not in ("X", "Y", "Z"):
        raise ValueError("Invalid axis.")

    # Walidacja liczby części
    if (
        not isinstance(number_of_parts, int)
        or isinstance(number_of_parts, bool)
        or number_of_parts < 2
    ):
        raise ValueError(
            "number_of_parts must be an integer >= 2."
        )

    # Walidacja minimalnego wymiaru
    if (
        isinstance(min_dimension, bool)
        or not isinstance(min_dimension, (int, float))
        or not math.isfinite(min_dimension)
        or min_dimension <= 0
    ):
        raise ValueError("min_dimension must be positive.")

    box = scope.box

    # Wybór granic podziału
    if axis == "X":
        start = box.min_x
        end = box.max_x

    elif axis == "Y":
        start = box.min_y
        end = box.max_y

    else:
        start = box.min_z
        end = box.max_z

    dimension = end - start

    # Sprawdzenie, czy podział jest możliwy
    if dimension < number_of_parts * min_dimension:
        return None

    # Obliczenie rozmiaru jednej części
    step = dimension / number_of_parts

    scopes = []

    for i in range(number_of_parts):

        part_start = start + i * step
        part_end = (
            end
            if i == number_of_parts - 1
            else start + (i + 1) * step
        )

        new_box = box.copy()

        if axis == "X":
            new_box.min_x = part_start
            new_box.max_x = part_end

        elif axis == "Y":
            new_box.min_y = part_start
            new_box.max_y = part_end

        else:
            new_box.min_z = part_start
            new_box.max_z = part_end

        scopes.append(
            Scope(new_box, scope.symbol)
        )

    return scopes

def split_by_ratios(scope, axis, ratios, min_dimension=15):
    """
    Dzieli Scope na części według zadanych proporcji.

    ratios określa względny rozmiar każdej części.
    Przykład: [0.4, 0.6].
    """

    if axis not in ("X", "Y", "Z"):
        raise ValueError("Invalid axis.")

    if not isinstance(ratios, (list, tuple)) or len(ratios) < 2:
        raise ValueError("At least two ratios are required.")

    if min_dimension <= 0:
        raise ValueError("min_dimension must be positive.")

    if any(
        isinstance(ratio, bool)
        or not isinstance(ratio, (int, float))
        or not math.isfinite(ratio)
        or ratio <= 0
        for ratio in ratios
    ):
        raise ValueError("Ratios must be positive finite numbers.")

    total_ratio = sum(ratios)

    box = scope.box

    if axis == "X":
        start, end = box.min_x, box.max_x
    elif axis == "Y":
        start, end = box.min_y, box.max_y
    else:
        start, end = box.min_z, box.max_z

    dimension = end - start

    if dimension < len(ratios) * min_dimension:
        return None

    normalized_ratios = [
        ratio / total_ratio
        for ratio in ratios
    ]

    parts = []
    current_position = start

    for index, ratio in enumerate(normalized_ratios):

        if index == len(ratios) - 1:
            next_position = end
        else:
            next_position = (
                current_position + dimension * ratio
            )

        if next_position - current_position < min_dimension:
            return None

        new_box = box.copy()

        if axis == "X":
            new_box.min_x = current_position
            new_box.max_x = next_position

        elif axis == "Y":
            new_box.min_y = current_position
            new_box.max_y = next_position

        else:
            new_box.min_z = current_position
            new_box.max_z = next_position

        parts.append(Scope(new_box, scope.symbol))
        current_position = next_position

    return parts

import random


def generate_random_ratios(number_of_parts, min_ratio=0.25, max_ratio=0.75):
    """
    Generuje losowe proporcje dla zadanej liczby części.
    """

    if (
        not isinstance(number_of_parts, int)
        or isinstance(number_of_parts, bool)
        or number_of_parts < 2
    ):
        raise ValueError("number_of_parts must be at least 2.")

    if not 0 < min_ratio <= max_ratio:
        raise ValueError("Invalid ratio range.")

    ratios = [
        random.uniform(min_ratio, max_ratio)
        for _ in range(number_of_parts)
    ]

    total = sum(ratios)

    return [
        ratio / total
        for ratio in ratios
    ]