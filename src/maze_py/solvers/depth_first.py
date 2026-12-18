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
        parents = {tree.root: None}
        depth = {tree.root: 0}
        explored = []

        while stack:
            cell = stack.pop()
            explored.append(cell)

            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parents[cell].coords) if parents[cell] else None,
                    distance=depth[cell],
                )

            if cell == target_cell:
                break

            for neighbor in cell.links:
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
