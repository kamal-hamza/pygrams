from kiwisolver import Constraint, Expression
from kiwisolver import Variable
from typing import TYPE_CHECKING, Optional, Any

if TYPE_CHECKING:
    from pygrams.core.diagram import Diagram

class Node:
    
    def __init__(self, id: str, width: float, height: float, icon_path: str, diagram: 'Diagram' = None) -> None:
        self.id: str = id
        self.width: float = width
        self.height: float = height
        self.icon_path: str = icon_path
        # Create Cassowary variables for the x and y positions of the node
        self.x: Variable = Variable(f"{self.id}x")
        self.y: Variable = Variable(f"{self.id}y")
        self.diagram: Optional['Diagram'] = diagram if diagram is not None else None
        
    @property
    def right(self) -> Expression:
        return self.x + self.width
        
    @property
    def bottom(self) -> Expression:
        return self.y + self.height
    
    @property
    def center_x(self) -> Expression:
        return self.x + self.width / 2
        
    @property
    def center_y(self) -> Expression:
        return self.y + self.height / 2
      
    def left_of(self, other: 'Node', gap: float = 20) -> None:
        if self.diagram is None:
            raise ValueError(f"Node '{self.id} must be added to a diagram before adding constraints.")
        
        constraint: Constraint= (self.right + gap <= other.x)
        self.diagram.add_constraint(constraint)
        
    def above(self, other: 'Node', gap: float = 20) -> None:
        if self.diagram is None:
            raise ValueError(f"Node '{self.id} must be added to a diagram before adding constraints.")
        
        constraint: Constraint = (self.bottom + gap <= other.y)
        self.diagram.add_constraint(constraint)
        
    def right_of(self, other: 'Node', gap: float = 20) -> None:
        if self.diagram is None:
            raise ValueError(f"Node '{self.id} must be added to a diagram before adding constraints.")
        
        constraint: Constraint = (self.x >= other.right + gap)
        self.diagram.add_constraint(constraint)
        
    def below(self, other: 'Node', gap: float = 20) -> None:
        if self.diagram is None:
            raise ValueError(f"Node '{self.id} must be added to a diagram before adding constraints.")
        
        constraint: Constraint = (self.y >= other.bottom + gap)
        self.diagram.add_constraint(constraint)
    
    def align_vertical(self, other: 'Node') -> None:
        if self.diagram is None:
            raise ValueError(f"Node '{self.id} must be added to a diagram before adding constraints.")
        
        constraint: Constraint = (self.center_x == other.center_x)
        self.diagram.add_constraint(constraint)
    
    def align_horizontal(self, other: 'Node') -> None:
        if self.diagram is None:
            raise ValueError(f"Node '{self.id} must be added to a diagram before adding constraints.")
        
        constraint: Constraint = (self.center_y == other.center_y)
        self.diagram.add_constraint(constraint)
    
    def __repr__(self) -> str:
        return (
            f"Node({self.id!r}, "
            f"x={self.x.value():.1f}, y={self.y.value():.1f}, "
            f"w={self.width}, h={self.height}"
        )