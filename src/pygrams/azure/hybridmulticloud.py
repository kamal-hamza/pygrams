import os
from pygrams.core.node import Node

class AzureOperator5GCore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'hybridmulticloud', 'azure-operator-5g-core.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureProgrammableConnectivity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'hybridmulticloud', 'azure-programmable-connectivity.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureOperatorNexus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'hybridmulticloud', 'azure-operator-nexus.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureOperatorInsights(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'hybridmulticloud', 'azure-operator-insights.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureOperatorServiceManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'hybridmulticloud', 'azure-operator-service-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

