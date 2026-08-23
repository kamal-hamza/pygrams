from pygrams.core.line_jump import calculate_line_jumps

def test_jumps():
    # Horizontal line from (10, 50) to (100, 50)
    path_1 = [(10, 50), (100, 50)]
    
    # Vertical line from (50, 10) to (50, 100) crossing the horizontal
    path_2 = [(50, 10), (50, 100)]
    
    res = calculate_line_jumps([path_1, path_2], jump_radius=5.0)
    
    print()
    print("P1:", res[0])
    print("P2:", res[1])
    
    # P1 should be untouched
    assert res[0] == "M 10 50 L 100 50"
    
    # P2 should have a jump at y=50
    assert "A 5.0 5.0 0 0 1 50 55.0" in res[1]

test_jumps()
