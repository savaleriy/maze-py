"""Поиск в глубину (DFS) для решения лабиринтов."""

from __future__ import annotations

from typing import Dict, List, Set, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DepthFirstSolver(MazeSolver):
    """Итеративный DFS по стеку (LIFO)."""

    name = "dfs"

    def _traverse(
        self,
        tree: MazeTree,
        target: Tuple[int, int],
        *,
        recorder: AnimationRecorder | None = None,
    ) -> Tuple[List[Cell], List[Cell]]:
        target_cell = tree.grid.cell(*target)
        start_cell = tree.root

        stack: List[Cell] = [start_cell]
        parents: Dict[Cell, Cell | None] = {start_cell: None}
        depth: Dict[Cell, int] = {start_cell: 0}
        visited: Set[Cell] = set()
        explored: List[Cell] = []

        while stack:
            cell = stack.pop()
            if cell in visited:
                continue

            visited.add(cell)
            explored.append(cell)

            if recorder:
                parent = parents[cell]
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parent.coords) if parent is not None else None,
                    distance=depth[cell],
                )

            if cell is target_cell:
                break

            # Обратный порядок сохраняет привычный порядок обхода соседей при pop()
            neighbors = list(cell.links.keys())
            for neighbor in reversed(neighbors):
                if neighbor in visited:
                    continue
                if neighbor not in parents:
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