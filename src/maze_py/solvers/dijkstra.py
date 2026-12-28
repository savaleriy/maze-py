"""Заготовка алгоритма Дейкстры.

Здесь нужно реализовать поиск пути минимальной суммарной стоимости во
взвешенном лабиринте. Сейчас метод ``_traverse`` намеренно поднимает
``NotImplementedError`` - CLI покажет это сообщение.
"""

from __future__ import annotations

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

        distances = {tree.root: 0}
        parent = {tree.root: None}
        unvisited = [tree.root]
        visited = []

        while unvisited:
            cell = min(unvisited, key=lambda current: distances[current])
            unvisited.remove(cell)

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
                    distance=distances[cell],
                )

            if cell == target_cell:
                break

            for next_cell in cell.links:
                new_distance = distances[cell] + tree.grid.move_cost(cell, next_cell)

                if next_cell not in distances or new_distance < distances[next_cell]:
                    distances[next_cell] = new_distance
                    parent[next_cell] = cell

                    if next_cell not in unvisited:
                        unvisited.append(next_cell)

        path = self._build_path(parent, target_cell)

        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(cell.coords) for cell in path],
            )

        return path, visited
