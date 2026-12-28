"""
Модуль DFS-решателя лабиринтов.
Алгоритм поиска в глубину (Depth-First Search) для нахождения пути в лабиринте.
"""

from __future__ import annotations

from typing import Dict, List, Set, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DepthFirstSolver(MazeSolver):
    """
    Реализация алгоритма поиска в глубину (DFS) для решения лабиринтов.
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

        stack: List[Cell] = [tree.root]
        parents: Dict[Cell, Cell | None] = {tree.root: None}
        depth: Dict[Cell, int] = {tree.root: 0}
        visited: Set[Cell] = set()
        explored: List[Cell] = []

        while stack:
            cell = stack.pop()

            if cell in visited:
                continue
            visited.add(cell)
            explored.append(cell)

            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parents[cell].coords) if parents[cell] else None,
                    distance=depth[cell],
                )

            if cell is target_cell:
                break

            for neighbor in cell.links:
                if neighbor not in visited:
                    parents[neighbor] = cell
                    depth[neighbor] = depth[cell] + 1
                    stack.append(neighbor)

        path = self._build_path(parents, target_cell)

        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored
