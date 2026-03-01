import os
from pygrams.core.node import Node

class Newrelic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'logging', 'newrelic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Datadog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'logging', 'datadog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Papertrail(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'logging', 'papertrail.png'))
        super().__init__(id, width, height, icon_path, diagram)

