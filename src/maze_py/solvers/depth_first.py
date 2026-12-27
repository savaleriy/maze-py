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
        goal = tree.grid.cell(*target)
        stack = [tree.root]
        parents = {tree.root: None}
        depth = {tree.root: 0}
        explored = []

        while stack:
            cur = stack.pop()
            explored.append(cur)

            if recorder:
                p = parents[cur]
                p_coords = list(p.coords) if p else None
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cur.coords),
                    parent=p_coords,
                    distance=depth[cur],
                )

            if cur == goal:
                break

            for n in cur.links:
                if n not in parents:
                    parents[n] = cur
                    depth[n] = depth[cur] + 1
                    stack.append(n)

        path = self._build_path(parents, goal)

        if path and recorder:
            cells = []
            for step in path:
                cells.append(list(step.coords))
            recorder.record("solve", "path", cells=cells)

        return path, explored
