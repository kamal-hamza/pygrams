import os
from pygrams.core.node import Node

class AzureSustainability(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'newicons', 'azure-sustainability.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraConnectSync(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'newicons', 'entra-connect-sync.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Osconfig(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'newicons', 'osconfig.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageActions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'newicons', 'storage-actions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraConnectHealth(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'newicons', 'entra-connect-health.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IcmTroubleshooting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'newicons', 'icm-troubleshooting.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ConnectedVehiclePlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'newicons', 'connected-vehicle-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

