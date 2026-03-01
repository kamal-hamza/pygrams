import os
from pygrams.core.node import Node

class TransferAppliance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'migration', 'transfer-appliance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MigrateComputeEngine(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'migration', 'migrate-compute-engine.png'))
        super().__init__(id, width, height, icon_path, diagram)

