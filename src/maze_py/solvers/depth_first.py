"""
Модуль DFS-решателя лабиринтов.
Алгоритм поиска в глубину (Depth-First Search) для обхода лабиринта.
"""

from __future__ import annotations  # Для отложенных аннотаций типов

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

    name = "dfs"  # Идентификатор алгоритма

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

        # 1. ИНИЦИАЛИЗАЦИЯ
        target_cell = tree.grid.cell(*target)

        # Используем обычный список как стек (LIFO): добавляем и извлекаем с конца
        stack: List[Cell] = [tree.root]

        # Словарь родителей для восстановления пути
        parents: Dict[Cell, Cell | None] = {tree.root: None}

        # Порядок исследования клеток
        explored: List[Cell] = []

        # 2. ОСНОВНОЙ ЦИКЛ DFS
        while stack:
            # Извлекаем последнюю добавленную клетку (LIFO)
            cell = stack.pop()

            # Добавляем в список исследованных
            explored.append(cell)

            # Запись анимации
            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parents[cell].coords) if parents[cell] else None,
                )

            # 3. ПРОВЕРКА ЦЕЛИ
            if cell is target_cell:
                break  # Путь найден — выходим

            # 4. ИССЛЕДОВАНИЕ СОСЕДЕЙ
            # Важно: добавляем соседей в обратном порядке, чтобы порядок обхода
            # соответствовал ожидаемому (например, вверх, вправо, вниз, влево)
            # Это не обязательно, но помогает в визуализации и предсказуемости
            neighbors = list(cell.links)
            # Перебираем в обратном порядке, чтобы первый сосед оказался на вершине стека
            for neighbor in reversed(neighbors):
                if neighbor in parents:
                    continue

                parents[neighbor] = cell
                stack.append(neighbor)  # Кладём на вершину стека

        # 5. ВОССТАНОВЛЕНИЕ ПУТИ
        path = self._build_path(parents, target_cell)

        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored