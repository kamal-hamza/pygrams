import os
from pygrams.core.node import Node

class Flagger(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'gitops', 'flagger.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Argocd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'gitops', 'argocd.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Flux(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'gitops', 'flux.png'))
        super().__init__(id, width, height, icon_path, diagram)

