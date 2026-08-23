from pygrams.core.router import OrthogonalRouter
from pygrams.core.node import Node
from pygrams.core.edge import Edge

def test_astar_simple():
    class MockVar:
        def __init__(self, val): self.val = val
        def value(self): return self.val

    class MockNode:
        def __init__(self, id, x, y, width, height, center_x, center_y):
            self.id = id
            self.x = MockVar(x)
            self.y = MockVar(y)
            self.width = width
            self.height = height
            self.center_x = MockVar(center_x)
            self.center_y = MockVar(center_y)
            self.right = MockVar(x + width)
            self.bottom = MockVar(y + height)

    api = MockNode("API", 0, 0, 50, 50, 25, 25)
    db = MockNode("DB", 200, 0, 50, 50, 225, 25)

    edge = Edge(api, db, "")
    router = OrthogonalRouter([edge], [api, db])
    
    print("\nGrid Nodes:", len(router.grid.nodes))
    total_edges = sum(len(e) for e in router.grid.edges.values())
    print("Grid Edges (Bidirectional):", total_edges)
    
    # Check start and end grid points
    sx, sy, tx, ty = router.edge_ports[edge]
    print(f"Edge Start Port: {sx}, {sy}")
    print(f"Edge Target Port: {tx}, {ty}")
    
    print("Bounds stored in cm:")
    for b in router.grid.cm.get_all_bounds():
        print(f"  {b}")
        
    for current, edges in router.grid.edges.items():
        if (50, 25.0) == current:
            print("Edges from start port:", edges)
    
    path = router.route_edge(edge)
    print("\nPath:", path)
    
test_astar_simple()
