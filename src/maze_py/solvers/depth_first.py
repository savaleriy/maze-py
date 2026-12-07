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
    возвращается назад из тупиков. Это нормально - в подземелье с ловушками
    DFS как раз показывает "любой путь", а BFS и Дейкстра - "дешёвый".

    Подсказки:

    * стек (LIFO) - обычный ``list``: ``append`` и ``pop``;
    * храните ``parents`` (клетка -> родитель) и ``visited``;
    * ``self._build_path(parents, target)`` восстановит путь;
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
        raise NotImplementedError(
            "DepthFirstSolver._traverse ещё не реализован: "
            "напишите алгоритм в src/maze_py/solvers/depth_first.py"
        )
