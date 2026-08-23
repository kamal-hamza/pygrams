import os
import base64
from typing import List, Optional
from jinja2 import Environment, FileSystemLoader

from kiwisolver.exceptions import UnsatisfiableConstraint
from kiwisolver import Constraint, Solver

from pygrams.core.exceptions import LayoutConflictError
from pygrams.core.node import Node
from pygrams.core.edge import Edge
from pygrams.core.grid import Grid
from pygrams.core.group import Group
from pygrams.core.router import OrthogonalRouter
from pygrams.core import exporter

class Diagram:
    
    def __init__(self, name: str, nodes: Optional[List[Node]] = None, constraints: Optional[List[Constraint]] = None, edges: Optional[List[Edge]] = None) -> None:
        self.name: str = name
        self.nodes: List[Node] = nodes if nodes is not None else []
        self.constraints: List[Constraint] = constraints if constraints is not None else []
        self.solver: Solver = Solver()
        self.edges: List[Edge] = edges if edges is not None else []
        self.grids: List[Grid] = []
        self.groups: List[Group] = []
        
        for constraint in self.constraints:
            self.solver.addConstraint(constraint)
        
    def add_node(self, node: Node) -> None:
        # Add diagram to node
        node.diagram = self
        if not self.nodes:
            # If first node, set it at the origin to anchor the system
            self.add_constraint(node.x == 0)
            self.add_constraint(node.y == 0)
            
        self.nodes.append(node)
        
    def add_group(self, group: Group) -> None:
        group.bind_to_diagram(self)
        self.groups.append(group)
        
    def add_edge(self, edge: Edge) -> None:
        self.edges.append(edge)
       
    def add_constraint(self, constraint: Constraint) -> None:
        self.constraints.append(constraint)
        try:
            self.solver.addConstraint(constraint)
        except UnsatisfiableConstraint:
            # Remove the last constraint since it caused a conflict
            self.constraints.pop()  
            raise LayoutConflictError(f"Constraint {constraint} is unsatisfiable with current constraints.")
        
    def add_grid(self, grid: Grid) -> None:
                grid.bind_to_diagram(self)
                self.grids.append(grid)
    
    def solve(self) -> None:
        self.solver.updateVariables()

    def render(self, filename: str) -> None:
        self.solve()
        
        all_xs = [n.x.value() for n in self.nodes] + [g.x.value() for g in self.groups]
        all_ys = [n.y.value() for n in self.nodes] + [g.y.value() for g in self.groups]
        all_rights = [n.right.value() for n in self.nodes] + [g.right.value() for g in self.groups]
        all_bottoms = [n.bottom.value() for n in self.nodes] + [g.bottom.value() for g in self.groups]

        min_x = min(all_xs) if all_xs else 0
        min_y = min(all_ys) if all_ys else 0
        max_r = max(all_rights) if all_rights else 0
        max_b = max(all_bottoms) if all_bottoms else 0
        
        padding = 40
        max_width = (max_r - min_x) + padding
        max_height = (max_b - min_y) + padding

        context = {
            "canvas": {"width": max_width, "height": max_height},
            "groups": [],
            "edges": [],
            "nodes": []
        }

        # Populate Groups
        sorted_groups = sorted(self.groups, key=lambda g: g.width.value() * g.height.value(), reverse=True)
        for group in sorted_groups:
            context["groups"].append({
                "id": group.id,
                "x": group.x.value() - min_x + padding/2,
                "y": group.y.value() - min_y + padding/2,
                "width": group.width.value(),
                "height": group.height.value()
            })

        # Populate Nodes
        for node in self.nodes:
            icon_data = None
            if getattr(node, "icon_path", None) and os.path.exists(node.icon_path):
                with open(node.icon_path, "rb") as img_f:
                    encoded = base64.b64encode(img_f.read()).decode("utf-8")
                    icon_data = f"data:image/png;base64,{encoded}"

            context["nodes"].append({
                "id": node.id,
                "x": node.x.value() - min_x + padding/2,
                "y": node.y.value() - min_y + padding/2,
                "width": node.width,
                "height": node.height,
                "icon": icon_data
            })

        # Populate Edges
        router = OrthogonalRouter(self.edges, self.nodes)
        edge_paths = router.route_all(padding, min_x, min_y)
        for edge in self.edges:
            context["edges"].append({
                "path": edge_paths.get(edge, "")
            })

        # Render using Jinja2
        current_dir = os.path.dirname(os.path.abspath(__file__))
        template_dir = os.path.join(current_dir, "..", "templates")
        
        env = Environment(loader=FileSystemLoader(template_dir))
        template = env.get_template("diagram.svg.j2")
        
        svg_output = template.render(context)

        with open(filename, "w") as f:
            f.write(svg_output)
            
        print(f"Diagram rendered via Jinja to {filename}")