from pygrams.core.router import CollisionManager
from pygrams.core.node import Node
import pytest

def test_collision_manager_inflation():
    manager = CollisionManager()
    
    # Since we can't easily mock kiwisolver variables without a solver, 
    # we'll mock the required node attributes specifically for the CollisionManager.
    class MockNode:
        def __init__(self, id, x, y, width, height):
            self.id = id
            # Collision manager uses .value() or direct float
            class MockVar:
                def __init__(self, val): self.val = val
                def value(self): return self.val
            self.x = MockVar(x)
            self.y = MockVar(y)
            self.width = width
            self.height = height

    node = MockNode("test", 100, 100, 50, 50)
    
    manager.add_node(node, padding=15)
    
    # Node bounds: 100, 100 to 150, 150
    # Inflated bounds (padding 15): 85, 85 to 165, 165
    
    # Test a line passing completely outside (x=50)
    hits = manager.get_collisions((50, 0), (50, 200))
    assert len(hits) == 0, "Line outside should not hit"
    
    # Test a line passing through the padded area, but outside the actual node (x=90)
    hits = manager.get_collisions((90, 0), (90, 200))
    assert len(hits) == 1, "Line through padded area should hit"
    assert hits[0] == "test"
    
    # Test a line passing directly through the node (x=125)
    hits = manager.get_collisions((125, 0), (125, 200))
    assert len(hits) == 1, "Line through node should hit"

