import os
from pygrams.core.node import Node

class CollaborativeService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azureecosystem', 'collaborative-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Applens(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azureecosystem', 'applens.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureHybridCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azureecosystem', 'azure-hybrid-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

