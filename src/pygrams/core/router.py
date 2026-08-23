from typing import List, Dict, Tuple, TYPE_CHECKING
import rtree

if TYPE_CHECKING:
    from pygrams.core.node import Node
    from pygrams.core.edge import Edge


class CollisionManager:
    def __init__(self):
        self.idx = rtree.index.Index()
        self.entities = {}
        self._id_counter = 0
        
    def add_node(self, node: 'Node', padding: float = 15.0):
        # We need absolute coordinates. Assuming they are solved.
        x = node.x.value()
        y = node.y.value()
        w = node.width if isinstance(node.width, (int, float)) else node.width.value()
        h = node.height if isinstance(node.height, (int, float)) else node.height.value()
        
        # Inflated bounds
        min_x = x - padding
        min_y = y - padding
        max_x = x + w + padding
        max_y = y + h + padding
        
        # rtree requires (left, bottom, right, top)
        bounds = (min_x, min_y, max_x, max_y)
        
        self.idx.insert(self._id_counter, bounds)
        self.entities[self._id_counter] = node.id
        self._id_counter += 1
        
    def get_collisions(self, start: Tuple[float, float], end: Tuple[float, float]) -> List[str]:
        # To find collisions with a line segment, we query the bounding box of the line itself.
        # This is a fast preliminary check.
        min_x = min(start[0], end[0])
        min_y = min(start[1], end[1])
        max_x = max(start[0], end[0])
        max_y = max(start[1], end[1])
        
        # We can add a tiny epsilon to a perfectly straight line so it has an area to query
        if min_x == max_x:
            max_x += 0.002
        if min_y == max_y:
            max_y += 0.002
            
        # Shrink the query slightly so lines lying EXACTLY on the inflated bounds don't hit
        q_min_x = min_x + 0.001
        q_min_y = min_y + 0.001
        q_max_x = max(max_x - 0.001, q_min_x)
        q_max_y = max(max_y - 0.001, q_min_y)
        
        hits = list(self.idx.intersection((q_min_x, q_min_y, q_max_x, q_max_y)))
        
        # For orthogonal lines, the bounding box of the line IS the line (plus epsilon), 
        # so R-Tree intersection is sufficient.
        return [self.entities[hit_id] for hit_id in hits]
        
    def get_all_bounds(self) -> List[Tuple[float, float, float, float]]:
        # rtree.index.Index.bounds property returns the overall bounds
        # but we want individual item bounds.
        bounds = []
        for i in range(self._id_counter):
            bounds.append(tuple(self.idx.properties.get_bounds(i)) if hasattr(self.idx, 'properties') and hasattr(self.idx.properties, 'get_bounds') else self.idx.get_bounds(i) if hasattr(self.idx, 'get_bounds') else self.idx.intersection(self.idx.bounds, objects=True))
            
        # Proper way to get all objects in rtree
        all_objects = list(self.idx.intersection(self.idx.bounds, objects=True))
        return [obj.bbox for obj in all_objects]


class HananGridGraph:
    def __init__(self, collision_manager: CollisionManager, ports: List[Tuple[float, float]], extra_margin: float = 50.0):
        self.cm = collision_manager
        self.ports = ports
        self.extra_margin = extra_margin
        
        self.xs = set()
        self.ys = set()
        
        self.nodes = set() # Set of (x, y)
        self.edges = {}    # Dict[(x,y)] -> List[(nx, ny)]
        
        self._build_grid()
        
    def _build_grid(self):
        # 1. Collect all unique X and Y coordinates
        for bx1, by1, bx2, by2 in self.cm.get_all_bounds():
            self.xs.add(bx1)
            self.xs.add(bx2)
            self.ys.add(by1)
            self.ys.add(by2)
            
        for px, py in self.ports:
            self.xs.add(px)
            self.ys.add(py)
            
        # Add a margin around the whole graph so routing can go around the outside
        if self.xs and self.ys:
            min_x, max_x = min(self.xs), max(self.xs)
            min_y, max_y = min(self.ys), max(self.ys)
            self.xs.update([min_x - self.extra_margin, max_x + self.extra_margin])
            self.ys.update([min_y - self.extra_margin, max_y + self.extra_margin])
            
        sorted_xs = sorted(list(self.xs))
        sorted_ys = sorted(list(self.ys))
        
        # 2. Build graph nodes
        for x in sorted_xs:
            for y in sorted_ys:
                self.nodes.add((x, y))
                self.edges[(x, y)] = []
                
        # Map stubs to the entities they belong to so we can exclude them from collisions
        port_entities = {}
        router = self.cm.router_ref
        for edge, coords in router.edge_ports.items():
            s_face, t_face = router.edge_faces[edge]
            sx, sy, tx, ty = coords
            s_stub = router._get_stub(sx, sy, s_face)
            t_stub = router._get_stub(tx, ty, t_face)
            port_entities[s_stub] = edge.source.id
            port_entities[t_stub] = edge.target.id
            
        # 3. Create edges and filter by collision
        for i, x in enumerate(sorted_xs):
            for j, y in enumerate(sorted_ys):
                current = (x, y)
                
                # We need to temporarily remove exclusions logic entirely!
                # If we exclude a node, then A* might choose to route THROUGH the interior of that node
                # to get to the other side. That's a huge bug waiting to happen.
                # However, stubs are placed exactly on the inflated boundary.
                # So if we simply shrink the bounds query (which we did by 0.001), 
                # passing exactly ALONG the inflated boundary is technically safe.
                # Let's verify `self.cm.get_collisions(current, right)` works.
                
                # Connect Right
                if i < len(sorted_xs) - 1:
                    right = (sorted_xs[i+1], y)
                    if not self.cm.get_collisions(current, right):
                        self.edges[current].append(right)
                        self.edges[right].append(current) # Assuming undirected
                        
                # Connect Up (Visually down in SVG coordinates, but y increases)
                if j < len(sorted_ys) - 1:
                    up = (x, sorted_ys[j+1])
                    if not self.cm.get_collisions(current, up):
                        self.edges[current].append(up)
                        self.edges[up].append(current)


class OrthogonalRouter:
    def __init__(self, edges: List['Edge'], nodes: List['Node']):
        self.edges = edges
        self.nodes = nodes
        
        self.cm = CollisionManager()
        self.padding_amount = 20.0
        for node in self.nodes:
            self.cm.add_node(node, padding=self.padding_amount)
        
        # Mapping from (entity_id, face) -> list of edges
        self.node_faces: Dict[Tuple[str, str], List['Edge']] = {}
        # Mapping from edge -> [start_x, start_y, end_x, end_y]
        self.edge_ports: Dict['Edge', List[float]] = {}
        self.edge_faces: Dict['Edge', Tuple[str, str]] = {}
        
        # Usage tracking for Milestone 5 (Cost Matrix Channeling)
        self.edge_usage_cost: Dict[Tuple[Tuple[float, float], Tuple[float, float]], int] = {}
        
        self._calculate_ports()
        self.cm.router_ref = self
        
        # Build the Hanan Grid based on stubs!
        all_stubs = []
        for edge, coords in self.edge_ports.items():
            s_face, t_face = self.edge_faces[edge]
            sx, sy, tx, ty = coords
            all_stubs.append(self._get_stub(sx, sy, s_face))
            all_stubs.append(self._get_stub(tx, ty, t_face))
            
        self.grid = HananGridGraph(self.cm, all_stubs)

    def _calculate_ports(self) -> None:
        entities = {}
        # 1. Group edges by face and collect entities
        for edge in self.edges:
            entities[edge.source.id] = edge.source
            entities[edge.target.id] = edge.target
            
            s_cx = edge.source.center_x.value()
            s_cy = edge.source.center_y.value()
            t_cx = edge.target.center_x.value()
            t_cy = edge.target.center_y.value()
            
            dx = t_cx - s_cx
            dy = t_cy - s_cy
            
            source_face = ""
            target_face = ""
            
            if abs(dx) > abs(dy):
                # HORIZONTAL
                if dx > 0:
                    source_face = "right"
                    target_face = "left"
                else:
                    source_face = "left"
                    target_face = "right"
            else:
                # VERTICAL
                if dy > 0:
                    source_face = "bottom"
                    target_face = "top"
                else:
                    source_face = "top"
                    target_face = "bottom"
            
            self.node_faces.setdefault((edge.source.id, source_face), []).append(edge)
            self.node_faces.setdefault((edge.target.id, target_face), []).append(edge)
            self.edge_faces[edge] = (source_face, target_face)
            
        # 2. Assign coordinates to each edge along its face
        for (node_id, face), edges_on_face in self.node_faces.items():
            # Sort edges so they don't cross each other when routed
            sorted_edges = self._sort_edges_for_face(edges_on_face, node_id, face)
            
            entity = entities.get(node_id)
            if not entity:
                continue
                
            n_edges = len(sorted_edges)
            
            for i, edge in enumerate(sorted_edges):
                frac = (i + 1) / (n_edges + 1)
                
                # Default init [start_x, start_y, end_x, end_y]
                if edge not in self.edge_ports:
                    self.edge_ports[edge] = [0.0, 0.0, 0.0, 0.0] 
                
                port_idx = 0 if edge.source.id == node_id else 2 
                
                if face == "top":
                    x = entity.x.value() + entity.width * frac if hasattr(entity, 'width') and not isinstance(entity.width, type(entity.x)) else entity.x.value() + entity.width.value() * frac
                    y = entity.y.value()
                elif face == "bottom":
                    x = entity.x.value() + entity.width * frac if hasattr(entity, 'width') and not isinstance(entity.width, type(entity.x)) else entity.x.value() + entity.width.value() * frac
                    y = entity.bottom.value()
                elif face == "left":
                    x = entity.x.value()
                    y = entity.y.value() + entity.height * frac if hasattr(entity, 'height') and not isinstance(entity.height, type(entity.y)) else entity.y.value() + entity.height.value() * frac
                elif face == "right":
                    x = entity.right.value()
                    y = entity.y.value() + entity.height * frac if hasattr(entity, 'height') and not isinstance(entity.height, type(entity.y)) else entity.y.value() + entity.height.value() * frac
                else:
                    x = entity.center_x.value()
                    y = entity.center_y.value()
                    
                self.edge_ports[edge][port_idx] = x
                self.edge_ports[edge][port_idx + 1] = y

    def _sort_edges_for_face(self, edges: List['Edge'], node_id: str, face: str) -> List['Edge']:
        def get_other_coord(edge: 'Edge') -> float:
            other = edge.target if edge.source.id == node_id else edge.source
            if face in ("top", "bottom"):
                return other.center_x.value()
            else:
                return other.center_y.value()
        
        # Sort so we don't accidentally cross lines on the same face block
        sorted_edges = sorted(edges, key=get_other_coord)
        return sorted_edges

    def _heuristic(self, a: Tuple[float, float], b: Tuple[float, float]) -> float:
        # Manhattan distance
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def _a_star(self, start: Tuple[float, float], goal: Tuple[float, float]) -> List[Tuple[float, float]]:
        import heapq
        
        frontier = []
        heapq.heappush(frontier, (0, start))
        came_from = {start: None}
        cost_so_far = {start: 0.0}
        
        def get_nearest(pt):
            if pt in self.grid.nodes: return pt
            return min(self.grid.nodes, key=lambda n: self._heuristic(pt, n))
            
        grid_start = get_nearest(start)
        grid_goal = get_nearest(goal)
        
        if grid_start != start:
            came_from[grid_start] = start
            cost_so_far[grid_start] = self._heuristic(start, grid_start)
            heapq.heappush(frontier, (cost_so_far[grid_start], grid_start))

        while frontier:
            _, current = heapq.heappop(frontier)
            
            if current == grid_goal:
                break
                
            for next in self.grid.edges.get(current, []):
                dist = self._heuristic(current, next)
                penalty = self.edge_usage_cost.get((current, next), 0) + self.edge_usage_cost.get((next, current), 0)
                new_cost = cost_so_far[current] + dist + penalty
                
                if next not in cost_so_far or new_cost < cost_so_far[next]:
                    cost_so_far[next] = new_cost
                    priority = new_cost + self._heuristic(next, grid_goal)
                    heapq.heappush(frontier, (priority, next))
                    came_from[next] = current
                    
        path = []
        if grid_goal in came_from:
            current = grid_goal
            while current is not None:
                path.append(current)
                current = came_from[current]
            path.reverse()
            
            if grid_goal != goal:
                path.append(goal)
                
            for i in range(len(path) - 1):
                seg = (path[i], path[i+1])
                self.edge_usage_cost[seg] = self.edge_usage_cost.get(seg, 0) + 50.0 
        
        return path

    def _simplify_path(self, path: List[Tuple[float, float]]) -> List[Tuple[float, float]]:
        if len(path) <= 2:
            return path
            
        simplified = [path[0]]
        for i in range(1, len(path) - 1):
            prev = simplified[-1]
            curr = path[i]
            next = path[i+1]
            
            dx1, dy1 = curr[0] - prev[0], curr[1] - prev[1]
            dx2, dy2 = next[0] - curr[0], next[1] - curr[1]
            
            if (dx1 == 0 and dx2 == 0) or (dy1 == 0 and dy2 == 0):
                continue
            simplified.append(curr)
            
        simplified.append(path[-1])
        return simplified

    def route_edge(self, edge: 'Edge', padding: float = 0, offset_x: float = 0, offset_y: float = 0) -> str:
        paths_dict = self.route_all(padding, offset_x, offset_y)
        return paths_dict.get(edge, "")

    def _get_stub(self, x: float, y: float, face: str) -> Tuple[float, float]:
        if face == "top": return x, y - self.padding_amount
        if face == "bottom": return x, y + self.padding_amount
        if face == "left": return x - self.padding_amount, y
        if face == "right": return x + self.padding_amount, y
        return x, y

    def route_all(self, padding: float = 0, offset_x: float = 0, offset_y: float = 0) -> Dict['Edge', str]:
        raw_paths = {}
        path_list = []
        edge_list = []
        
        for edge in self.edges:
            if edge not in self.edge_ports:
                s_cx = edge.source.center_x.value()
                s_cy = edge.source.center_y.value()
                t_cx = edge.target.center_x.value()
                t_cy = edge.target.center_y.value()
                raw_path = [(s_cx, s_cy), (t_cx, t_cy)]
            else:
                sx, sy, tx, ty = self.edge_ports[edge]
                s_face, t_face = self.edge_faces[edge]
                
                start_stub = self._get_stub(sx, sy, s_face)
                end_stub = self._get_stub(tx, ty, t_face)
                
                path = self._a_star(start_stub, end_stub)
                
                if path:
                    simplified = self._simplify_path(path)
                    raw_path = [(sx, sy)] + simplified + [(tx, ty)]
                    raw_path = self._simplify_path(raw_path)
                else:
                    print(f"Warning: A* failed to find path for {edge.source.id} -> {edge.target.id}")
                    dx = tx - sx
                    dy = ty - sy
                    if abs(dx) > abs(dy):
                        mid_x = (sx + tx) / 2
                        raw_path = [(sx, sy), (mid_x, sy), (mid_x, ty), (tx, ty)]
                    else:
                        mid_y = (sy + ty) / 2
                        raw_path = [(sx, sy), (sx, mid_y), (tx, mid_y), (tx, ty)]
                        
            adjusted_path = []
            for px, py in raw_path:
                adj_x = px - offset_x + padding / 2
                adj_y = py - offset_y + padding / 2
                adjusted_path.append((adj_x, adj_y))
                
            raw_paths[edge] = adjusted_path
            path_list.append(adjusted_path)
            edge_list.append(edge)
            
        from pygrams.core.line_jump import calculate_line_jumps
        svg_strings = calculate_line_jumps(path_list)
        
        return {edge_list[i]: svg_strings[i] for i in range(len(edge_list))}
