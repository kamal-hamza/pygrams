from typing import List, Dict, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from pygrams.core.node import Node
    from pygrams.core.edge import Edge

class OrthogonalRouter:
    def __init__(self, edges: List['Edge']):
        self.edges = edges
        
        # Mapping from (entity_id, face) -> list of edges
        self.node_faces: Dict[Tuple[str, str], List['Edge']] = {}
        # Mapping from edge -> (start_x, start_y, end_x, end_y)
        self.edge_ports: Dict['Edge', List[float]] = {}
        
        self._calculate_ports()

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
        
        # Depending on the face, the axis coordinate goes from low to high
        # E.g. top face: x goes left to right.
        # If the other coordinate was higher, we match it to the higher x (right side)
        return sorted_edges

    def route_edge(self, edge: 'Edge', padding: float = 0, offset_x: float = 0, offset_y: float = 0) -> str:
        if edge not in self.edge_ports:
            # Fallback pathing (should not be hit, but safe backup)
            s_cx = edge.source.center_x.value() - offset_x + padding / 2
            s_cy = edge.source.center_y.value() - offset_y + padding / 2
            t_cx = edge.target.center_x.value() - offset_x + padding / 2
            t_cy = edge.target.center_y.value() - offset_y + padding / 2
            return f"M {s_cx} {s_cy} L {t_cx} {t_cy}"
            
        sx, sy, tx, ty = self.edge_ports[edge]
        
        start_x = sx - offset_x + padding / 2
        start_y = sy - offset_y + padding / 2
        end_x = tx - offset_x + padding / 2
        end_y = ty - offset_y + padding / 2
        
        dx = end_x - start_x
        dy = end_y - start_y
        
        # Same dominant direction logic as original but connecting precise ports
        if abs(dx) > abs(dy):
            mid_x = (start_x + end_x) / 2
            return f"M {start_x} {start_y} L {mid_x} {start_y} L {mid_x} {end_y} L {end_x} {end_y}"
        else:
            mid_y = (start_y + end_y) / 2
            return f"M {start_x} {start_y} L {start_x} {mid_y} L {end_x} {mid_y} L {end_x} {end_y}"
