"""Заготовка алгоритма Дейкстры.

Здесь нужно реализовать поиск пути минимальной суммарной стоимости во
взвешенном лабиринте. Сейчас метод ``_traverse`` намеренно поднимает
``NotImplementedError`` - CLI покажет это сообщение.
"""

from __future__ import annotations

import heapq
from itertools import count
from typing import List, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DijkstraSolver(MazeSolver):
    """Найдите путь минимальной стоимости во взвешенном графе.

    Что уже готово в движке:

    * ``tree.root`` - стартовая клетка, ``tree.grid.cell(*target)`` - цель;
    * ``tree.grid.move_cost(cell, neighbor)`` - стоимость перехода: вес
      прохода x стоимость клетки (ловушка дороже);
    * ``cell.links`` - словарь "сосед -> вес прохода";
    * ``self._build_path(parents, target)`` восстанавливает путь по словарю
      "клетка -> родитель" (как в ``breadth_first.py``);
    * ``self._path_cost(path)`` считает сумму весов - вызывается в ``solve``
      автоматически для статистики.
    * записывайте шаги через ``recorder.record('solve', 'explore', cell=...,
      parent=..., distance=cost)``; ``distance`` - стоимость достижения
      клетки (у BFS это число шагов, у Дейкстры - накопленная стоимость),
      по ней визуализатор красит клетки.
    """

    name = "dijkstra"

    def _traverse(
        self,
        tree: MazeTree,
        target: Tuple[int, int],
        *,
        recorder: AnimationRecorder | None = None,
    ) -> Tuple[List[Cell], List[Cell]]:
        target_cell = tree.grid.cell(*target)
        order = count()
        queue = [(0.0, next(order), tree.root)]
        distances = {tree.root: 0.0}
        parents = {tree.root: None}
        explored = []

        while queue:
            cost, _, cell = heapq.heappop(queue)
            if cost > distances[cell]:
                continue

            explored.append(cell)
            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parents[cell].coords) if parents[cell] else None,
                    distance=cost,
                )

            if cell == target_cell:
                break

            for neighbor in cell.links:
                new_cost = cost + tree.grid.move_cost(cell, neighbor)
                if neighbor not in distances or new_cost < distances[neighbor]:
                    distances[neighbor] = new_cost
                    parents[neighbor] = cell
                    heapq.heappush(queue, (new_cost, next(order), neighbor))

        path = self._build_path(parents, target_cell)
        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored
