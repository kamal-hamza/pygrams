import os
from pygrams.core.node import Node

class Logs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'observability', 'logs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Observability(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'observability', 'observability.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Uptime(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'observability', 'uptime.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Metrics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'observability', 'metrics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Apm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'observability', 'apm.png'))
        super().__init__(id, width, height, icon_path, diagram)

