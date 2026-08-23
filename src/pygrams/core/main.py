import os
import sys

# To run cleanly if running directly from src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))

from pygrams.core.diagram import Diagram
from pygrams.core.node import Node
from pygrams.core.edge import Edge
from pygrams.core.group import Group
import pygrams.core.exporter as exporter

def main():
    diagram = Diagram("Complex Microservice Architecture")
    
    # Nodes
    user = Node("User", 60, 60, "")
    lb = Node("Load Balancer", 120, 60, "")
    gateway = Node("API Gateway", 120, 60, "")
    
    auth = Node("Auth Service", 100, 60, "")
    cache = Node("Redis Cache", 100, 60, "")
    
    primary_db = Node("Primary DB", 100, 60, "")
    replica_db1 = Node("Replica DB", 100, 60, "")
    
    payment = Node("Payment API", 100, 60, "")
    
    # ---------------- Layout Constraints ----------------
    
    diagram.add_node(user)
    diagram.add_node(lb)
    diagram.add_node(gateway)
    diagram.add_node(auth)
    diagram.add_node(cache)
    diagram.add_node(primary_db)
    diagram.add_node(replica_db1)
    diagram.add_node(payment)
    
    # Verticals
    lb.below(user, gap=50)
    lb.align_vertical(user)
    
    gateway.below(lb, gap=50)
    gateway.align_vertical(lb)
    
    primary_db.below(gateway, gap=150)
    primary_db.align_vertical(gateway)
    
    replica_db1.right_of(primary_db, gap=80)
    replica_db1.align_horizontal(primary_db)
    
    # DB Group
    db_group = Group("Database Cluster", [primary_db, replica_db1], padding=30)
    diagram.add_group(db_group)
    
    # Horizontals (Auth and Cache on sides of Gateway)
    auth.left_of(gateway, gap=120)
    auth.align_horizontal(gateway)
    
    cache.right_of(gateway, gap=120)
    cache.align_horizontal(gateway)
    
    # Payment API far right
    payment.right_of(db_group, gap=80)
    diagram.add_constraint(payment.y == gateway.y + 100)
    
    # ---------------- Edges ----------------
    
    diagram.add_edge(Edge(user, lb, "Traffic"))
    diagram.add_edge(Edge(lb, gateway, "Route"))
    
    # Gateway talks to Auth, Cache, DB, Payment
    diagram.add_edge(Edge(gateway, auth, "Verify"))
    diagram.add_edge(Edge(gateway, cache, "Lookup"))
    diagram.add_edge(Edge(gateway, primary_db, "Query"))
    diagram.add_edge(Edge(gateway, payment, "Charge"))
    
    # Auth talks to DB and Cache
    diagram.add_edge(Edge(auth, primary_db, "Users"))
    diagram.add_edge(Edge(auth, cache, "Tokens")) # This horizontal crosses Gateway -> DB vertical
    
    # Cache syncs to DB
    diagram.add_edge(Edge(cache, primary_db, "Write-behind"))
    
    # Multiple connections to force channel routing
    # Let's say LB has 3 parallel connections to Gateway
    for i in range(3):
        diagram.add_edge(Edge(lb, gateway, f"Stream {i}"))
        
    # Primary DB repilcation
    diagram.add_edge(Edge(primary_db, replica_db1, "Sync"))
    diagram.add_edge(Edge(replica_db1, primary_db, "Ack"))
    
    # Payment to Auth to verify tokens independently
    diagram.add_edge(Edge(payment, auth, "Validate"))
    
    # ---------------- Exports ----------------
    
    os.makedirs("output", exist_ok=True)
    svg_file = "output/complex_architecture.svg"
    diagram.render(svg_file)
    exporter.export_to_svg(diagram, svg_file.replace(".svg", "_export.svg"))
    
    print(f"Successfully generated complex diagram at {svg_file}")

if __name__ == "__main__":
    main()