import json
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from .diagram import Diagram

def export_to_svg(diagram: 'Diagram', filename: str) -> None:
    diagram.solve()
    
    all_xs = [n.x.value() for n in diagram.nodes] + [g.x.value() for g in diagram.groups]
    all_ys = [n.y.value() for n in diagram.nodes] + [g.y.value() for g in diagram.groups]
    all_rights = [n.right.value() for n in diagram.nodes] + [g.right.value() for g in diagram.groups]
    all_bottoms = [n.bottom.value() for n in diagram.nodes] + [g.bottom.value() for g in diagram.groups]
    
    min_x: float = min(all_xs) if all_xs else 0
    min_y: float = min(all_ys) if all_ys else 0
    max_r: float = max(all_rights) if all_rights else 0
    max_b: float = max(all_bottoms) if all_bottoms else 0
    
    padding: int = 40
    max_width: float = (max_r - min_x) + padding
    max_height: float = (max_b - min_y) + padding
    
    # Build SVG content
    svg_elements: List[str] = []
    svg_elements.append(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {max_width} {max_height}' width='{max_width}' height='{max_height}'>")
    
    sorted_groups = sorted(
        diagram.groups, 
        key=lambda g: g.width.value() * g.height.value(), 
        reverse=True
    )
            
    for group in sorted_groups:
        gx: float = group.x.value() - min_x + padding / 2
        gy: float = group.y.value() - min_y + padding / 2
        gw: float = group.width.value()
        gh: float = group.height.value()
        
        # Draw a dashed bounding box with a soft background
        svg_elements.append(
            f'  <rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" '
            # Use a slightly transparent fill so deeply nested groups get darker
            f'fill="rgba(241, 245, 249, 0.5)" stroke="#94a3b8" stroke-width="2" '
            f'stroke-dasharray="6 4" rx="12" />'
        )
        # Label
        svg_elements.append(
            f'  <text x="{gx + 15}" y="{gy + 25}" font-family="sans-serif" '
            f'font-size="14" font-weight="bold" fill="#475569" '
            f'dominant-baseline="middle" text-anchor="start">{group.id}</text>'
        )
    
    # Define Arrowheads for edges
    svg_elements.append('''  <defs>
        <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5"
            markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 0 L 10 5 L 0 10 z" fill="#94a3b8" />
        </marker>
      </defs>''')
    
    # Add a background
    svg_elements.append(f"<rect width='100%' height='100%' fill='#ffffff' />")
    
    # Loop through the edges and draw them 
    from pygrams.core.router import OrthogonalRouter
    router = OrthogonalRouter(diagram.edges, diagram.nodes)
    edge_paths = router.route_all(padding=padding, offset_x=min_x, offset_y=min_y)
    for edge in diagram.edges:
        path_d = edge_paths.get(edge, "")

        # Draw the path
        svg_elements.append(
            f'  <path d="{path_d}" fill="none" '
            f'stroke="#94a3b8" stroke-width="2" marker-end="url(#arrow)" />'
        )
    
    # Loop through the nodes and draw them
    for node in diagram.nodes:
        x: float = node.x.value() - min_x + padding / 2
        y: float = node.y.value() - min_y + padding / 2
        cx: float = node.center_x.value() - min_x + padding / 2
        cy: float = node.center_y.value() - min_y + padding / 2
        
        if getattr(node, "icon_path", None):
            # We draw the image, and put the text label underneath it
            icon_size: int = 40
            icon_x: float = cx - (icon_size / 2)
            icon_y: float = y + 10  # 10px padding from the top
            
            # The bounding box (optional, you can make this transparent for a cleaner look)
            svg_elements.append(
                f'  <rect x="{x}" y="{y}" width="{node.width}" height="{node.height}" '
                f'fill="none" stroke="none" />'
            )
            
            # The SVG image tag
            svg_elements.append(
                f'  <image href="{node.icon_path}" x="{icon_x}" y="{icon_y}" '
                f'width="{icon_size}" height="{icon_size}" />'
            )
            
            # The label text (placed at the bottom of the node)
            svg_elements.append(
                f'  <text x="{cx}" y="{node.bottom.value() - min_y + padding/2 - 10}" '
                f'font-family="sans-serif" font-size="12" fill="#0f172a" '
                f'dominant-baseline="middle" text-anchor="middle">{node.id}</text>'
            )
        else:
            # Draw Standard Text Node
            svg_elements.append(
                f'  <rect x="{x}" y="{y}" width="{node.width}" height="{node.height}" '
                f'fill="#e2e8f0" stroke="#475569" stroke-width="2" rx="8" />'
            )
            svg_elements.append(
                f'  <text x="{cx}" y="{cy}" font-family="sans-serif" font-size="14" fill="#0f172a" '
                f'dominant-baseline="middle" text-anchor="middle">{node.id}</text>'
            )
        
    # Close the SVG
    svg_elements.append("</svg>")
    
    # Write to File
    with open(filename, "w") as f:
        f.write("\n".join(svg_elements))

def export_to_json(diagram: 'Diagram', filename: str) -> None:
    # 1. Guarantee the math is solved
    diagram.solve()
    
    # 2. Calculate canvas bounds (same as SVG)
    padding: int = 40
    max_width: float = max([node.right.value() for node in diagram.nodes]) + padding if diagram.nodes else padding
    max_height: float = max([node.bottom.value() for node in diagram.nodes]) + padding if list(diagram.nodes) else padding

    # 3. Build the payload
    payload: dict = {
        "diagram_name": diagram.name,
        "canvas": {
            "width": max_width,
            "height": max_height,
            "padding": padding
        },
        "nodes": [],
        "groups": [],
        "edges": []
    }

    # 4. Extract Nodes
    for node in diagram.nodes:
        payload["nodes"].append({
            "id": node.id,
            # Rounding to 2 decimal places keeps the JSON clean and readable
            "x": round(node.x.value(), 2),
            "y": round(node.y.value(), 2),
            "width": round(node.width, 2),
            "height": round(node.height, 2),
            "center_x": round(node.center_x.value(), 2),
            "center_y": round(node.center_y.value(), 2),
            "icon": getattr(node, "icon_path", None)
        })

    # 5. Extract Groups
    for group in diagram.groups:
        # We want to know which nodes belong to this group for the frontend
        child_ids: List[str] = [child.id for child in group.children]
        
        payload["groups"].append({
            "id": group.id,
            "x": round(group.x.value(), 2),
            "y": round(group.y.value(), 2),
            "width": round(group.width.value(), 2),
            "height": round(group.height.value(), 2),
            "children": child_ids
        })

    # 6. Extract Edges
    for edge in diagram.edges:
        payload["edges"].append({
            "source": edge.source.id,
            "target": edge.target.id,
            "label": getattr(edge, "label", "")
        })

    # 7. Write to file
    with open(filename, "w") as f:
        json.dump(payload, f, indent=2)
        
    print(f"Diagram layout exported successfully to {filename}")
