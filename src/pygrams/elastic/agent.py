import os
from pygrams.core.node import Node

class Fleet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'agent', 'fleet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Agent(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'agent', 'agent.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Endpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'agent', 'endpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Integrations(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'agent', 'integrations.png'))
        super().__init__(id, width, height, icon_path, diagram)

