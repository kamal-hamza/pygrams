import os
from pygrams.core.node import Node

class Mistral(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'orchestration', 'mistral.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Blazar(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'orchestration', 'blazar.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Zaqar(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'orchestration', 'zaqar.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Heat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'orchestration', 'heat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Senlin(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'orchestration', 'senlin.png'))
        super().__init__(id, width, height, icon_path, diagram)

