from __future__ import annotations

import heapq
from typing import Dict, List, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DijkstraSolver(MazeSolver):
    name = "dijkstra"

    def _traverse(
        self,
        tree: MazeTree,
        target: Tuple[int, int],
        *,
        recorder: AnimationRecorder | None = None,
    ) -> Tuple[List[Cell], List[Cell]]:
        target_cell = tree.grid.cell(*target)

        counter = 0
        heap: List[Tuple[float, int, Cell]] = [(0.0, counter, tree.root)]
        best_cost: Dict[Cell, float] = {tree.root: 0.0}
        parents: Dict[Cell, Cell | None] = {tree.root: None}
        explored: List[Cell] = []

        while heap:
            cost, _, cell = heapq.heappop(heap)

            if cost > best_cost.get(cell, float("inf")):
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

            if cell is target_cell:
                break

            for neighbor in cell.links:
                new_cost = cost + tree.grid.move_cost(cell, neighbor)
                if new_cost < best_cost.get(neighbor, float("inf")):
                    best_cost[neighbor] = new_cost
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

