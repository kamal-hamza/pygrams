import os
from pygrams.core.node import Node

class Newrelic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'alerting', 'newrelic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Xmatters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'alerting', 'xmatters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Opsgenie(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'alerting', 'opsgenie.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pushover(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'alerting', 'pushover.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pagerduty(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'alerting', 'pagerduty.png'))
        super().__init__(id, width, height, icon_path, diagram)

