from typing import List, Tuple

def calculate_line_jumps(paths: List[List[Tuple[float, float]]], jump_radius: float = 4.0) -> List[str]:
    """
    Takes a list of orthogonal paths (each path is a list of (x, y) tuples)
    and returns a list of SVG path strings (e.g. "M x y L x y A ...").
    When a vertical line crosses a horizontal line, the vertical line gets a jump arc.
    """
    
    # 1. Collect all horizontal and vertical segments
    # Format: (x1, y1, x2, y2, path_index, segment_index)
    horizontals = []
    verticals = []
    
    for p_idx, path in enumerate(paths):
        for s_idx in range(len(path) - 1):
            x1, y1 = path[s_idx]
            x2, y2 = path[s_idx + 1]
            
            if y1 == y2:
                # Horizontal
                horizontals.append((min(x1, x2), y1, max(x1, x2), y1, p_idx, s_idx))
            elif x1 == x2:
                # Vertical
                verticals.append((x1, min(y1, y2), x1, max(y1, y2), p_idx, s_idx))

    # 2. Find all intersections
    # We will map (path_idx, seg_idx) -> List of intersection y-coordinates
    intersections = {}
    
    for h in horizontals:
        hx1, hy, hx2, _, _, _ = h
        for v in verticals:
            vx, vy1, _, vy2, v_pidx, v_sidx = v
            
            # Check if they cross (with a tiny epsilon to ignore touching lines)
            if hx1 + 0.1 < vx < hx2 - 0.1 and vy1 + 0.1 < hy < vy2 - 0.1:
                # Record the intersection on the vertical line
                seg_key = (v_pidx, v_sidx)
                if seg_key not in intersections:
                    intersections[seg_key] = []
                intersections[seg_key].append(hy)
                
    # 3. Build the final SVG strings
    svg_strings = []
    for p_idx, path in enumerate(paths):
        commands = []
        
        for s_idx in range(len(path) - 1):
            x1, y1 = path[s_idx]
            x2, y2 = path[s_idx + 1]
            
            # Start of the path
            if s_idx == 0:
                commands.append(f"M {x1} {y1}")
                
            seg_key = (p_idx, s_idx)
            if seg_key in intersections:
                # This vertical segment has intersections!
                # Sort the intersection Ys based on the direction of travel
                direction = 1 if y2 > y1 else -1
                sorted_ys = sorted(intersections[seg_key], reverse=(direction == -1))
                
                # Calculate overlapping jump zones
                jumps = []
                for iy in sorted_ys:
                    start_y = iy - (jump_radius * direction)
                    end_y = iy + (jump_radius * direction)
                    jumps.append([start_y, end_y])
                    
                for i in range(len(jumps) - 1):
                    curr_j = jumps[i]
                    next_j = jumps[i+1]
                    
                    if direction == 1 and curr_j[1] > next_j[0]:
                        mid = (sorted_ys[i] + sorted_ys[i+1]) / 2.0
                        curr_j[1] = mid
                        next_j[0] = mid
                    elif direction == -1 and curr_j[1] < next_j[0]:
                        mid = (sorted_ys[i] + sorted_ys[i+1]) / 2.0
                        curr_j[1] = mid
                        next_j[0] = mid
                        
                curr_y = y1
                for start_y, end_y in jumps:
                    if (direction == 1 and start_y > curr_y) or (direction == -1 and start_y < curr_y):
                        commands.append(f"L {x1} {start_y}")
                        
                    # Arc
                    dist = abs(end_y - start_y)
                    if dist > 0:
                        r = max(jump_radius, dist / 2.0)
                        sweep = 1 if direction == 1 else 0
                        commands.append(f"A {r} {r} 0 0 {sweep} {x1} {end_y}")
                        
                    curr_y = end_y
                    
                # Draw the rest of the line to the final point
                commands.append(f"L {x2} {y2}")
            else:
                # Normal line
                commands.append(f"L {x2} {y2}")
                
        svg_strings.append(" ".join(commands))
        
    return svg_strings
