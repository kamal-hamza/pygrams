import os
from pygrams.core.node import Node

class RemoteRendering(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'mixedreality', 'remote-rendering.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SpatialAnchorAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'mixedreality', 'spatial-anchor-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

