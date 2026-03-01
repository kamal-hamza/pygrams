import os
from pygrams.core.node import Node

class Zeromq(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'queue', 'zeromq.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Celery(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'queue', 'celery.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Activemq(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'queue', 'activemq.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Emqx(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'queue', 'emqx.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nats(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'queue', 'nats.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kafka(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'queue', 'kafka.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rabbitmq(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'queue', 'rabbitmq.png'))
        super().__init__(id, width, height, icon_path, diagram)

