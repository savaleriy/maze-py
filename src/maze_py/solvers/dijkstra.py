"""Алгоритм Дейкстры для поиска пути минимальной стоимости в лабиринте."""

from __future__ import annotations

import heapq
from itertools import count
from typing import Dict, List, Set, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DijkstraSolver(MazeSolver):
    """Поиск кратчайшего по стоимости пути с помощью min-heap."""

    name = "dijkstra"

    def _traverse(
        self,
        tree: MazeTree,
        target: Tuple[int, int],
        *,
        recorder: AnimationRecorder | None = None,
    ) -> Tuple[List[Cell], List[Cell]]:
        target_cell = tree.grid.cell(*target)
        start_cell = tree.root

        counter = count()
        heap: List[Tuple[float, int, Cell]] = [(0.0, next(counter), start_cell)]

        dist: Dict[Cell, float] = {start_cell: 0.0}
        parents: Dict[Cell, Cell | None] = {start_cell: None}
        settled: Set[Cell] = set()
        explored: List[Cell] = []

        while heap:
            cost, _, cell = heapq.heappop(heap)
            if cell in settled:
                continue

            settled.add(cell)
            explored.append(cell)

            if recorder:
                parent = parents[cell]
                recorder.record(
                    "solve",
                    "explore",
                    cell=list(cell.coords),
                    parent=list(parent.coords) if parent is not None else None,
                    distance=cost,
                )

            if cell is target_cell:
                break

            for neighbor in cell.links:
                if neighbor in settled:
                    continue

                step_cost = tree.grid.move_cost(cell, neighbor)
                new_cost = cost + step_cost

                if new_cost < dist.get(neighbor, float("inf")):
                    dist[neighbor] = new_cost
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