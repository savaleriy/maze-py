"""Заготовка поиска в глубину (DFS).

Реализуйте обход по стеку; готовый BFS лежит в ``breadth_first.py``.
"""

from __future__ import annotations

from typing import Dict, List, Set, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DepthFirstSolver(MazeSolver):
    """Найдите любой путь от ``tree.root`` до цели.

    DFS не гарантирует кратчайший путь: он идёт вглубь, пока может, и
    возвращается назад из тупиков. Это нормально - в лабиринте с ловушками
    DFS как раз показывает "любой путь", а BFS и Дейкстра - "дешёвый".
    * записывайте шаги через ``recorder.record('solve', 'explore', cell=...,
      parent=...)``; при желании добавьте ``distance=depth`` (число шагов
      от старта), чтобы визуализатор раскрасил клетки по глубине.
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

        # Стек для DFS (LIFO): (клетка, родитель, глубина_в_шагах)
        stack: List[Tuple[Cell, Cell | None, int]] = [(tree.root, None, 0)]
        parents: Dict[Cell, Cell | None] = {}
        explored: List[Cell] = []
        visited: Set[Cell] = set()

        while stack:
            cell, parent, cell_depth = stack.pop()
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
                    distance=cell_depth,
                )

            if cell is target_cell:
                break

            for neighbor in cell.links:
                if neighbor not in visited:
                    stack.append((neighbor, cell, cell_depth + 1))

        path = self._build_path(parents, target_cell)

        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored
