from pygrams.core.diagram import Diagram
from pygrams.core.node import Node
from pygrams.core.edge import Edge
import pygrams.core.exporter as exporter

diagram = Diagram("Crossover Test")

# Create nodes for a crossover
n1 = Node("Top", 50, 50, "")
n2 = Node("Bottom", 50, 50, "")
n3 = Node("Left", 50, 50, "")
n4 = Node("Right", 50, 50, "")

diagram.add_node(n1)
diagram.add_node(n2)
diagram.add_node(n3)
diagram.add_node(n4)

# Top / Bottom
n2.below(n1, gap=150)
n2.align_vertical(n1)

# Left / Right
n3.left_of(n1, gap=100)
n4.right_of(n1, gap=100)

# Shift Left/Right down to the middle of Top/Bottom
diagram.add_constraint(n3.y == (n1.y + n2.y) / 2)
n4.align_horizontal(n3)

# Add crossing edges
diagram.add_edge(Edge(n1, n2, "Vertical"))
diagram.add_edge(Edge(n3, n4, "Horizontal"))

diagram.render("test_render_crossover.svg")
exporter.export_to_svg(diagram, "test_exporter_crossover.svg")

print("Created crossover test SVGs!")
