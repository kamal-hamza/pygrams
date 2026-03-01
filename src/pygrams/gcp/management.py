import os
from pygrams.core.node import Node

class Support(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'management', 'support.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Quotas(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'management', 'quotas.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Project(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'management', 'project.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Billing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'management', 'billing.png'))
        super().__init__(id, width, height, icon_path, diagram)

