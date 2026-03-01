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
        
        
    def _calculate_orthogonal_path(self, edge: Edge, padding: int, offset_x: float, offset_y: float) -> str:
        # Source coordinates
        s_cx: float = edge.source.center_x.value() - offset_x + padding / 2
        s_cy: float = edge.source.center_y.value() - offset_y + padding / 2
        s_left: float = edge.source.x.value() - offset_x + padding / 2
        s_right: float = edge.source.right.value() - offset_x + padding / 2
        s_top: float = edge.source.y.value() - offset_y + padding / 2
        s_bottom: float = edge.source.bottom.value() - offset_y + padding / 2
        
        # Target coordinates
        t_cx: float = edge.target.center_x.value() - offset_x + padding / 2
        t_cy: float = edge.target.center_y.value() - offset_y + padding / 2
        t_left: float = edge.target.x.value() - offset_x + padding / 2
        t_right: float = edge.target.right.value() - offset_x + padding / 2
        t_top: float = edge.target.y.value() - offset_y + padding / 2
        t_bottom: float = edge.target.bottom.value() - offset_y + padding / 2

        # Determine dominant direction (is it mostly horizontal or vertical?)
        dx: float = t_cx - s_cx
        dy: float = t_cy - s_cy

        if abs(dx) > abs(dy):
            # HORIZONTAL DOMINANT
            if dx > 0:  # Target is to the right
                start_x, start_y = s_right, s_cy
                end_x, end_y = t_left, t_cy
            else:       # Target is to the left
                start_x, start_y = s_left, s_cy
                end_x, end_y = t_right, t_cy
            
            mid_x: float = (start_x + end_x) / 2
            path_d: str = f"M {start_x} {start_y} L {mid_x} {start_y} L {mid_x} {end_y} L {end_x} {end_y}"
        else:
            # VERTICAL DOMINANT
            if dy > 0:  # Target is below
                start_x, start_y = s_cx, s_bottom
                end_x, end_y = t_cx, t_top
            else:       # Target is above
                start_x, start_y = s_cx, s_top
                end_x, end_y = t_cx, t_bottom
            
            mid_y: float = (start_y + end_y) / 2
            path_d: str = f"M {start_x} {start_y} L {start_x} {mid_y} L {end_x} {mid_y} L {end_x} {end_y}"
            
        return path_d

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
        for edge in self.edges:
            path_d = self._calculate_orthogonal_path(edge, padding, min_x, min_y) 
            context["edges"].append({
                "path": path_d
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