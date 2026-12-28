from __future__ import annotations
from typing import List, Tuple
from ..animation import AnimationRecorder
from ..grid import Cell, MazeTree
from .base import MazeSolver


class DepthFirstSolver(MazeSolver):
    name = "dfs"

    def _traverse(
        self,
        tree: MazeTree,
        target: Tuple[int, int],
        *,
        recorder: AnimationRecorder | None = None,
    ) -> Tuple[List[Cell], List[Cell]]:
        target_cell = tree.grid.cell(*target)
        stack = [(tree.root, None)]         
        parents: dict[Cell, Cell | None] = {}
        depth: dict[Cell, int] = {}
        explored: List[Cell] = []

        while stack:
            cell, parent = stack.pop()       

            if cell in parents:
                continue                 

            parents[cell] = parent
            depth[cell] = 0 if parent is None else depth[parent] + 1
            explored.append(cell)

            if recorder:
                recorder.record(
                    "solve", "explore",
                    cell=cell, parent=parent, distance=depth[cell]
                )

            if cell is target_cell:
                break

            for neighbor in cell.links:
                if neighbor not in parents:
                    stack.append((neighbor, cell))

        path = self._build_path(parents, target_cell)
        return path, explored
