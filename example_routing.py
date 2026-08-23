from pygrams.core.diagram import Diagram
from pygrams.core.node import Node
from pygrams.core.edge import Edge
import pygrams.core.exporter as exporter

diagram = Diagram("Dynamic Routing Test")

api = Node("API", 50, 50, "")
db = Node("Database", 50, 50, "")

diagram.add_node(api)
diagram.add_node(db)

db.below(api, gap=150)
db.align_vertical(api)

# Add 5 edges connecting the bottom of API to top of DB
for index in range(5):
    diagram.add_edge(Edge(api, db, str(index)))

diagram.render("test_render_dynamic.svg")
exporter.export_to_svg(diagram, "test_exporter_dynamic.svg")

print("Created dynamic port test SVGs!")
