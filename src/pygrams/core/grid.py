from kiwisolver import Variable
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from pygrams.core.node import Node
    from pygrams.core.diagram import Diagram

class Grid:
    
    def __init__(self, id: str, rows: int, cols: int, gap: float = 60) -> None:
        self.id: str = id
        self.rows: int = rows
        self.cols: int = cols
        self.gap: float = gap
        self.diagram: Optional["Diagram"] = None
        
        # A 2x2 grid has 3 lines (edges) per axis: [Left, Middle, Right]
        self.col_lines: List[Variable] = [Variable(f"{self.id}_col_{i}") for i in range(cols + 1)]
        self.row_lines: List[Variable] = [Variable(f"{self.id}_row_{i}") for i in range(rows + 1)]

    def bind_to_diagram(self, diagram: "Diagram") -> None:
        self.diagram = diagram
        
        # 1. Enforce minimum gaps between the grid lines
        for i in range(self.cols):
            diagram.add_constraint(self.col_lines[i+1] >= self.col_lines[i] + self.gap)
            
        for i in range(self.rows):
            diagram.add_constraint(self.row_lines[i+1] >= self.row_lines[i] + self.gap)

    def place(self, node: "Node", row: int, col: int) -> None:
        if self.diagram is None:
            raise ValueError(f"Grid '{self.id}' must be added to a Diagram before placing nodes.")
        if not (0 <= row < self.rows) or not (0 <= col < self.cols):
            raise IndexError(f"Placement out of bounds for {self.rows}x{self.cols} grid.")
            
        # 2. Node must fit completely inside the cell boundaries
        self.diagram.add_constraint(node.x >= self.col_lines[col])
        self.diagram.add_constraint(node.right <= self.col_lines[col+1])
        self.diagram.add_constraint(node.y >= self.row_lines[row])
        self.diagram.add_constraint(node.bottom <= self.row_lines[row+1])
        
        # 3. Center the node perfectly inside the cell
        cell_center_x = (self.col_lines[col] + self.col_lines[col+1]) / 2
        cell_center_y = (self.row_lines[row] + self.row_lines[row+1]) / 2
        
        self.diagram.add_constraint(node.center_x == cell_center_x)
        self.diagram.add_constraint(node.center_y == cell_center_y)