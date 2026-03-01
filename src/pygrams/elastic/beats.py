import os
from pygrams.core.node import Node

class Filebeat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'filebeat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Auditbeat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'auditbeat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Functionbeat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'functionbeat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Metricbeat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'metricbeat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Heartbeat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'heartbeat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Winlogbeat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'winlogbeat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Packetbeat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'packetbeat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Apm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'beats', 'apm.png'))
        super().__init__(id, width, height, icon_path, diagram)

