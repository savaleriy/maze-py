"""
Модуль DFS-решателя лабиринтов.
Алгоритм поиска в глубину (Depth-First Search) для обхода лабиринта.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DepthFirstSolver(MazeSolver):
    """
    Реализация алгоритма поиска в глубину (DFS) для решения лабиринтов.

    Ключевые особенности DFS:
    1. Исследует путь «вглубь», пока не упрётся в тупик
    2. Использует стек (LIFO - Last In, First Out)
    3. Не гарантирует кратчайший путь, но может быть быстрее в некоторых случаях
    4. Подходит для генерации и обхода лабиринтов, особенно рекурсивных структур
    """

    name = "dfs"

    def _traverse(
        self,
        tree: MazeTree,
        target: Tuple[int, int],
        *,
        recorder: AnimationRecorder | None = None,
    ) -> Tuple[List[Cell], List[Cell]]:
        """
        Основной метод обхода лабиринта с использованием DFS.

        Args:
            tree: Дерево лабиринта с корневой клеткой
            target: Координаты целевой клетки (x, y)
            recorder: Опциональный рекордер для анимации процесса

        Returns:
            Кортеж из (путь к цели, список всех исследованных клеток)
        """
        target_cell = tree.grid.cell(*target)
        stack: List[Cell] = [tree.root]
        parents: Dict[Cell, Cell | None] = {tree.root: None}
        explored: List[Cell] = []
        while stack:
            cell = stack.pop()
            explored.append(cell)
            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parents[cell].coords) if parents[cell] else None,
                )
            if cell is target_cell:
                break

            neighbors = list(cell.links)
            for neighbor in reversed(neighbors):
                if neighbor in parents:
                    continue

                parents[neighbor] = cell
                stack.append(neighbor)
                
        path = self._build_path(parents, target_cell)

        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored
