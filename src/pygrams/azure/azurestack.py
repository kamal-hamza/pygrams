import os
from pygrams.core.node import Node

class Capacity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azurestack', 'capacity.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Plans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azurestack', 'plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InfrastructureBackup(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azurestack', 'infrastructure-backup.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MultiTenancy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azurestack', 'multi-tenancy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Updates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azurestack', 'updates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class UserSubscriptions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azurestack', 'user-subscriptions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Offers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'azurestack', 'offers.png'))
        super().__init__(id, width, height, icon_path, diagram)

