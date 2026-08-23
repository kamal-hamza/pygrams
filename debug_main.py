import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "src")))

from pygrams.core.diagram import Diagram
from pygrams.core.node import Node
from pygrams.core.edge import Edge
from pygrams.core.group import Group
from pygrams.core.router import OrthogonalRouter

diagram = Diagram("Complex Microservice Architecture")

user = Node("User", 60, 60, "")
lb = Node("Load Balancer", 120, 60, "")
gateway = Node("API Gateway", 120, 60, "")
auth = Node("Auth Service", 100, 60, "")
cache = Node("Redis Cache", 100, 60, "")
primary_db = Node("Primary DB", 100, 60, "")
replica_db1 = Node("Replica DB", 100, 60, "")
payment = Node("Payment API", 100, 60, "")

diagram.add_node(user)
diagram.add_node(lb)
diagram.add_node(gateway)
diagram.add_node(auth)
diagram.add_node(cache)
diagram.add_node(primary_db)
diagram.add_node(replica_db1)
diagram.add_node(payment)

lb.below(user, gap=50)
lb.align_vertical(user)

gateway.below(lb, gap=50)
gateway.align_vertical(lb)

primary_db.below(gateway, gap=150)
primary_db.align_vertical(gateway)

replica_db1.right_of(primary_db, gap=80)
replica_db1.align_horizontal(primary_db)

db_group = Group("Database Cluster", [primary_db, replica_db1], padding=30)
diagram.add_group(db_group)

auth.left_of(gateway, gap=120)
auth.align_horizontal(gateway)

cache.right_of(gateway, gap=120)
cache.align_horizontal(gateway)

payment.right_of(db_group, gap=80)
diagram.add_constraint(payment.y == gateway.y + 100)

diagram.solve()

# We only care about Edge(Cache -> Primary DB)
e1 = Edge(cache, primary_db, "Write-behind")
router = OrthogonalRouter([e1], diagram.nodes)
paths = router.route_all(padding=0, offset_x=0, offset_y=0)
print("Path Found?", "Yes" if e1 in paths else "No")

# Print all nodes and bounds
for n in diagram.nodes:
    print(f"{n.id}: ({n.x.value()}, {n.y.value()}) -> ({n.right.value()}, {n.bottom.value()})")
    
# Print inflated bounds inside CM
print("\nInflated obstacles:")
for bx1, by1, bx2, by2 in router.cm.get_all_bounds():
    print(f"  ({bx1}, {by1}) -> ({bx2}, {by2})")

# Print edge ports
print("\nEdge Ports:")
for e, coords in router.edge_ports.items():
    print(coords)
