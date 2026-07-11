from typing import Dict, List, Tuple, Optional


def prune_cells(
    cell: Tuple[int, int],
    regions: Dict[str, List[Tuple[int, int]]]
) -> Tuple[Optional[Dict[str, List[Tuple[int, int]]]], List[Tuple[int, int]]]:
    row, col = cell
    blocked_cells: List[Tuple[int, int]] = []

    def is_blocked(candidate: Tuple[int, int]) -> bool:
        r, c = candidate
        return (
            r == row or
            c == col or
            (abs(r - row) <= 1 and abs(c - col) <= 1)
        )

    new_regions: Dict[str, List[Tuple[int, int]]] = {}

    for region_name, region_cells in regions.items():
        if cell in region_cells:
            remaining_cells = [c for c in region_cells if c != cell]
            blocked_cells.extend(remaining_cells)
            continue

        remaining: List[Tuple[int, int]] = []
        for candidate in region_cells:
            if is_blocked(candidate):
                blocked_cells.append(candidate)
            else:
                remaining.append(candidate)

        if not remaining:
            return None, []

        new_regions[region_name] = remaining

    return new_regions, blocked_cells


def solve(
    regions: Dict[str, List[Tuple[int, int]]],
    stack: List[dict],
    solution: List[Tuple[int, int]]
) -> bool:
    if not regions:
        return True

    region_name = min(regions, key=lambda r: len(regions[r]))

    for cell in regions[region_name]:
        solution.append(cell)

        new_regions, blocked = prune_cells(cell, regions)

        if new_regions is not None:
            stack.append({
                "action": "place",
                "queen": list(cell),
                "region": region_name,
                "blocked": [list(c) for c in blocked]
            })

            if solve(new_regions, stack, solution):
                return True

        stack.append({
            "action": "backtrack",
            "queen": list(cell),
            "region": region_name,
            "unblocked": [list(c) for c in blocked]
        })
        solution.pop()

    return False
