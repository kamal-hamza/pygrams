import os
from pygrams.core.node import Node

class AzureTokenService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'blockchain', 'azure-token-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OutboundConnection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'blockchain', 'outbound-connection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockchainApplications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'blockchain', 'blockchain-applications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AbsMember(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'blockchain', 'abs-member.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureBlockchainService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'blockchain', 'azure-blockchain-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Consortium(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'blockchain', 'consortium.png'))
        super().__init__(id, width, height, icon_path, diagram)

