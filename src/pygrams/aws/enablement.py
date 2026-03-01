import os
from pygrams.core.node import Node

class ManagedServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enablement', 'managed-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Support(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enablement', 'support.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomerEnablement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enablement', 'customer-enablement.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Iq(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enablement', 'iq.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ProfessionalServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enablement', 'professional-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

