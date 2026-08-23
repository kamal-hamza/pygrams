import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__) + "/src"))

from pygrams.core.diagram import Diagram
from pygrams.core.node import Node
from pygrams.core.edge import Edge
from pygrams.core.router import OrthogonalRouter, CollisionManager

diagram = Diagram("Debug")
primary_db = Node("Primary DB", 100, 60, "")
replica_db1 = Node("Replica DB", 100, 60, "")

diagram.add_node(primary_db)
diagram.add_node(replica_db1)

# primary_db is origin
diagram.add_constraint(primary_db.x == 0)
diagram.add_constraint(primary_db.y == 0)

replica_db1.right_of(primary_db, gap=80)
replica_db1.align_horizontal(primary_db)

diagram.solve()

e1 = Edge(primary_db, replica_db1, "Sync")
router = OrthogonalRouter([e1], [primary_db, replica_db1])
paths = router.route_all(padding=0, offset_x=0, offset_y=0)
print(paths)

# Also test cache -> primary db which is the other failing one
cache = Node("Redis Cache", 100, 60, "")
diagram.add_node(cache)
cache.right_of(replica_db1, gap=80) # just somewhere
cache.align_horizontal(replica_db1)
diagram.solve()

e2 = Edge(cache, primary_db, "Write-behind")
router2 = OrthogonalRouter([e2], [primary_db, replica_db1, cache])
paths2 = router2.route_all(padding=0, offset_x=0, offset_y=0)
print(paths2)
