from pygrams.core.diagram import Diagram
from pygrams.core.node import Node
from pygrams.core.edge import Edge
import pygrams.core.exporter as exporter

diagram = Diagram("A-Star Test")

# Create nodes
api = Node("API", 50, 50, "")
obstacle = Node("Obstacle", 100, 100, "")
db = Node("Database", 50, 50, "")

diagram.add_node(api)
diagram.add_node(obstacle)
diagram.add_node(db)

# Place obstacle right of API, and db right of obstacle
obstacle.right_of(api, gap=50)
obstacle.align_horizontal(api)

db.right_of(obstacle, gap=50)
db.align_horizontal(obstacle)

# Draw 3 edges from API to Database to test obstacle avoidance AND parallel routing
for index in range(3):
    diagram.add_edge(Edge(api, db, str(index)))

diagram.render("test_render_astar.svg")
exporter.export_to_svg(diagram, "test_exporter_astar.svg")

print("Created A* test SVGs!")
