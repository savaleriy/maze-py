"""Заготовка алгоритма Дейкстры.

Здесь нужно реализовать поиск пути минимальной суммарной стоимости во
взвешенном лабиринте. Сейчас метод ``_traverse`` намеренно поднимает
``NotImplementedError`` - CLI покажет это сообщение.
"""

from __future__ import annotations

import heapq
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
        goal = tree.grid.cell(*target)
        dist = {tree.root: 0.0}
        parents = {tree.root: None}
        done = set()
        explored = []

        cnt = 0
        q = [(0.0, cnt, tree.root)]

        while q:
            cost, idx, cur = heapq.heappop(q)
            if cur in done:
                continue

            done.add(cur)
            explored.append(cur)

            if recorder:
                p = parents[cur]
                p_coords = list(p.coords) if p else None
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cur.coords),
                    parent=p_coords,
                    distance=cost,
                )

            if cur == goal:
                break

            for n in cur.links:
                new_cost = cost + tree.grid.move_cost(cur, n)
                if n not in dist or new_cost < dist[n]:
                    dist[n] = new_cost
                    parents[n] = cur
                    cnt += 1
                    heapq.heappush(q, (new_cost, cnt, n))

        path = self._build_path(parents, goal)

        if path and recorder:
            cells = []
            for step in path:
                cells.append(list(step.coords))
            recorder.record("solve", "path", cells=cells)

        return path, explored
