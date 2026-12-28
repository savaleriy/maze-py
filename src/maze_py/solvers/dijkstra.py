"""Реализация алгоритма Дейкстры."""

from __future__ import annotations

import heapq
from typing import Dict, List, Set, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DijkstraSolver(MazeSolver):
    """Поиск пути минимальной суммарной стоимости во взвешенном лабиринте.

    Использует приоритетную очередь (``heapq``), всегда раскрывая клетку
    с наименьшей накопленной стоимостью достижения от старта.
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

        # Очередь с приоритетом: (накопленная_стоимость, счётчик, клетка).
        # Счётчик нужен, чтобы при равной стоимости не сравнивать объекты Cell.
        counter = 0
        heap: List[Tuple[float, int, Cell]] = [(0.0, counter, tree.root)]

        distances: Dict[Cell, float] = {tree.root: 0.0}
        parents: Dict[Cell, Cell | None] = {tree.root: None}
        visited: Set[Cell] = set()
        explored: List[Cell] = []

        while heap:
            current_cost, _, cell = heapq.heappop(heap)
            if cell in visited:
                continue

            visited.add(cell)
            explored.append(cell)

            if recorder:
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parents[cell].coords) if parents[cell] else None,
                    distance=current_cost,
                )

            if cell is target_cell:
                break

            for neighbor in cell.links:
                if neighbor in visited:
                    continue

                new_cost = current_cost + tree.grid.move_cost(cell, neighbor)
                if new_cost < distances.get(neighbor, float("inf")):
                    distances[neighbor] = new_cost
                    parents[neighbor] = cell
                    counter += 1
                    heapq.heappush(heap, (new_cost, counter, neighbor))

        path = self._build_path(parents, target_cell)
        if path and recorder:
            recorder.record(
                "solve",
                "path",
                cells=[list(step.coords) for step in path],
            )

        return path, explored
