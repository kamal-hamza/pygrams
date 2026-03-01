from pygrams.core.node import Node
class Edge:
    
    def __init__(self, source: Node, target: Node, label: str = "") -> None:
        self.source: Node = source
        self.target: Node = target
        self.label: str = label