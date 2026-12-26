from __future__ import annotations

import heapq
from typing import Dict, List, Tuple

from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver

class DijkstraSolver(MazeSolver):
    name = "dijkstra"

    def _traverse(self, tree: MazeTree, target: Tuple[int, int], *, recorder: AnimationRecorder | None = None) -> Tuple[List[Cell], List[Cell]]:
        target_cell = tree.grid.cell(*target)
        counter = 0
        heap: List[Tuple[float, int, Cell]] = [(0.0, counter, tree.root)]
        parents: Dict[Cell, Cell | None] = {tree.root: None}
        dist: Dict[Cell, float] = {tree.root: 0.0}
        explored: List[Cell] = []
        
        while heap:
            cost, _, cell = heapq.heappop(heap)
            
            if cost != dist[cell]: continue
            
            explored.append(cell)
            
            if recorder: recorder.record("solve", "explore", cell=list(cell.coords), parent=list(parents[cell].coords) if parents[cell] else None, distance=cost) # pyright: ignore
            
            if cell is target_cell: break
            
            for neighbor in cell.links:
                total = cost + tree.grid.move_cost(cell, neighbor)
                if neighbor in dist and total >= dist[neighbor]: continue
                dist[neighbor] = total
                parents[neighbor] = cell
                counter += 1
                heapq.heappush(heap, (total, counter, neighbor))

        path = self._build_path(parents, target_cell)
        
        if path and recorder: recorder.record("solve", "path", cells=[list(step.coords) for step in path])
        
        return path, explored
