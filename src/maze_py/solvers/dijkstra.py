"""Заготовка алгоритма Дейкстры.

Здесь нужно реализовать поиск пути минимальной суммарной стоимости во
взвешенном лабиринте. Сейчас метод ``_traverse`` намеренно поднимает
``NotImplementedError`` - CLI покажет это сообщение.
"""

from __future__ import annotations

import heapq
from itertools import count
from typing import Dict, List, Set, Tuple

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

        best_cost: Dict[Cell, float] = {tree.root: 0.0}
        parents: Dict[Cell, Cell | None] = {tree.root: None}
        explored: List[Cell] = []
        settled: Set[Cell] = set()

        # Счётчик не даёт куче heapq сравнивать объекты Cell при равной стоимости
        counter = count()
        heap: List[Tuple[float, int, Cell]] = [(0.0, next(counter), tree.root)]

        while heap:
            cost, _, cell = heapq.heappop(heap)
            if cell in settled:
                continue

            settled.add(cell)
            explored.append(cell)

            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parents[cell].coords) if parents[cell] else None,
                    distance=cost,
                )

            if cell is target_cell:
                break

            for neighbor in cell.links:
                if neighbor in settled:
                    continue

                new_cost = cost + tree.grid.move_cost(cell, neighbor)
                if new_cost < best_cost.get(neighbor, float("inf")):
                    best_cost[neighbor] = new_cost
                    parents[neighbor] = cell
                    heapq.heappush(heap, (new_cost, next(counter), neighbor))

        path = self._build_path(parents, target_cell)

        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored
