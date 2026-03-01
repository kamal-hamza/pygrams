from typing import TYPE_CHECKING, List, Optional, Any
from kiwisolver import Variable, strength, Expression

if TYPE_CHECKING:
    from pygrams.core.node import Node
    from pygrams.core.diagram import Diagram

class Group:
    
    def __init__(self, id: str, children: List['Node'], padding: float = 30.0) -> None:
        self.id: str = id
        self.children: List['Node'] = children 
        self.padding: float = padding
        self.diagram: Optional["Diagram"] = None
        
        # Group dimensions are flexible and determined by the positions of the nodes, but we can define variables for them
        self.x: Variable = Variable(f"{self.id}_x")
        self.y: Variable = Variable(f"{self.id}_y")
        self.right: Variable = Variable(f"{self.id}_right")
        self.bottom: Variable = Variable(f"{self.id}_bottom")
        
    @property
    def width(self) -> Expression:
        return self.right - self.x
    
    @property
    def height(self) -> Expression:
        return self.bottom - self.y
        
    @property
    def center_x(self) -> Expression:
        return self.x + self.width / 2
    
    @property
    def center_y(self) -> Expression:
        return self.y + self.height / 2
    
    def bind_to_diagram(self, diagram: "Diagram") -> None:
        self.diagram = diagram
        for node in self.children:
            diagram.add_constraint(self.x <= node.x - self.padding)
            diagram.add_constraint(self.y <= node.y - self.padding - 30)
            diagram.add_constraint(self.right >= node.right + self.padding)
            diagram.add_constraint(self.bottom >= node.bottom + self.padding)
    
        diagram.add_constraint((self.width == 0) | strength.weak)
        diagram.add_constraint((self.height == 0) | strength.weak)