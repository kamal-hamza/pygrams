import os
from pygrams.core.node import Node

class SyslogNg(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'logging', 'syslog-ng.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Fluentbit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'logging', 'fluentbit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rsyslog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'logging', 'rsyslog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Loki(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'logging', 'loki.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Graylog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'logging', 'graylog.png'))
        super().__init__(id, width, height, icon_path, diagram)

