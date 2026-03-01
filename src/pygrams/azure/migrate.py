import os
from pygrams.core.node import Node

class AzureStackEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migrate', 'azure-stack-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataBox(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migrate', 'data-box.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostManagementAndBilling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migrate', 'cost-management-and-billing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RecoveryServicesVaults(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migrate', 'recovery-services-vaults.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDataboxGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migrate', 'azure-databox-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureMigrate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migrate', 'azure-migrate.png'))
        super().__init__(id, width, height, icon_path, diagram)

