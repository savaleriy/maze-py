"""Реализация поиска в глубину (DFS)."""

from __future__ import annotations

from typing import Dict, List, Set, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DepthFirstSolver(MazeSolver):
    """Поиск пути от ``tree.root`` до цели методом поиска в глубину (DFS).

    Использует стек (LIFO) и множество посещённых клеток, чтобы корректно
    работать в лабиринтах с циклами (braiding) и не зацикливаться.
    """

    name = "dfs"

    def _traverse(
        self,
        tree: MazeTree,
        target: Tuple[int, int],
        *,
        recorder: AnimationRecorder | None = None,
    ) -> Tuple[List[Cell], List[Cell]]:
        target_cell = tree.grid.cell(*target)

        # Стек (LIFO): храним кортеж (клетка, родитель, глубина)
        stack: List[Tuple[Cell, Cell | None, int]] = [(tree.root, None, 0)]
        visited: Set[Cell] = set()
        parents: Dict[Cell, Cell | None] = {}
        explored: List[Cell] = []

        while stack:
            cell, parent, depth = stack.pop()
            if cell in visited:
                continue

            visited.add(cell)
            parents[cell] = parent
            explored.append(cell)

            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parent.coords) if parent else None,
                    distance=depth,
                )

            if cell is target_cell:
                break

            # Перебираем соседей в обратном порядке, чтобы первый из links
            # оказался на вершине стека и был исследован первым.
            for neighbor in reversed(list(cell.links)):
                if neighbor not in visited:
                    stack.append((neighbor, cell, depth + 1))

        path = self._build_path(parents, target_cell)
        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored
