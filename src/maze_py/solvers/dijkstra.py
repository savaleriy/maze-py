from __future__ import annotations
import heapq
from itertools import count
from typing import List, Tuple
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
        dist: dict[Cell, float] = {tree.root: 0.0}
        parents: dict[Cell, Cell | None] = {tree.root: None}
        explored: List[Cell] = []
        visited: set[Cell] = set()

        tiebreaker = count()
        heap: list[tuple[float, int, Cell]] = [(0.0, next(tiebreaker), tree.root)]

        while heap:
            cost, _, cell = heapq.heappop(heap)

            if cell in visited:
                continue
            if cost > dist.get(cell, float('inf')):
                continue

            visited.add(cell)
            explored.append(cell)

            if recorder:
                recorder.record(
                    "solve", "explore",
                    cell=cell, parent=parents.get(cell),
                    distance=cost
                )

            if cell is target_cell:
                break

            for neighbor, _weight in cell.links.items():
                if neighbor in visited:
                    continue
                new_cost = cost + tree.grid.move_cost(cell, neighbor)
                if new_cost < dist.get(neighbor, float('inf')):
                    dist[neighbor] = new_cost
                    parents[neighbor] = cell
                    heapq.heappush(heap, (new_cost, next(tiebreaker), neighbor))

        path = self._build_path(parents, target_cell)
        return path, explored
