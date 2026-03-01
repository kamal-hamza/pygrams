from pygrams.core.group import Group
from pygrams.core.edge import Edge
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from pygrams.core.node import Node
    from pygrams.core.diagram import Diagram

class Pipeline(Group):
    
    def __init__(self, id: str, steps: List["Node"], direction: str = "horizontal", gap: float = 60, padding: float = 30) -> None:
        # Pass the steps up to the Group class so it calculates the bounding box
        super().__init__(id, children=steps, padding=padding)
        self.steps: List["Node"] = steps
        self.direction: str = direction
        self.gap: float = gap

    def bind_to_diagram(self, diagram: "Diagram") -> None:
        # 1. Let the parent Group class do its shrink-wrap math
        super().bind_to_diagram(diagram)
        
        # 2. Automatically generate the constraints and edges between steps
        for i in range(len(self.steps) - 1):
            current_step = self.steps[i]
            next_step = self.steps[i + 1]
            
            if self.direction == "horizontal":
                # Push the next step to the right and lock it to the same Y-axis
                next_step.right_of(current_step, gap=self.gap)
                next_step.align_horizontal(current_step)
            elif self.direction == "vertical":
                # Push the next step below and lock it to the same X-axis
                next_step.below(current_step, gap=self.gap)
                next_step.align_vertical(current_step)
            else:
                raise ValueError(f"Invalid pipeline direction: {self.direction}. Use 'horizontal' or 'vertical'.")
                
            # Automatically create the visual connecting arrow!
            diagram.add_edge(Edge(current_step, next_step, ""))