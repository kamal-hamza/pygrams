def calculate_overlaps(ys, jump_radius, direction):
    jumps = []
    for iy in ys:
        start_y = iy - jump_radius * direction
        end_y = iy + jump_radius * direction
        jumps.append([start_y, end_y])
        
    for i in range(len(jumps) - 1):
        curr_j = jumps[i]
        next_j = jumps[i+1]
        
        if direction == 1 and curr_j[1] > next_j[0]:
            mid = (ys[i] + ys[i+1]) / 2.0
            curr_j[1] = mid
            next_j[0] = mid
        elif direction == -1 and curr_j[1] < next_j[0]:
            mid = (ys[i] + ys[i+1]) / 2.0
            curr_j[1] = mid
            next_j[0] = mid
            
    return jumps

ys = [100, 105, 120]
print("Dir 1:", calculate_overlaps(ys, 4.0, 1))

ys = [120, 105, 100]
print("Dir -1:", calculate_overlaps(ys, 4.0, -1))
