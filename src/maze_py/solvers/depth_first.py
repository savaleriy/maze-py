"""Заготовка поиска в глубину (DFS).

Реализуйте обход по стеку; готовый BFS лежит в ``breadth_first.py``.
"""

from __future__ import annotations

from typing import List, Tuple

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

        stack = [tree.root]
        parent = {tree.root: None}
        steps = {tree.root: 0}
        visited = []

        while stack:
            cell = stack.pop()
            visited.append(cell)

            if recorder:
                if parent[cell] is None:
                    prev = None
                else:
                    prev = list(parent[cell].coords)

                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=prev,
                    distance=steps[cell],
                )

            if cell == target_cell:
                break

            for next_cell in cell.links:
                if next_cell not in parent:
                    parent[next_cell] = cell
                    steps[next_cell] = steps[cell] + 1
                    stack.append(next_cell)

        path = self._build_path(parent, target_cell)

        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(cell.coords) for cell in path],
            )

        return path, visited
