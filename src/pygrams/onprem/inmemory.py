import os
from pygrams.core.node import Node

class Aerospike(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'inmemory', 'aerospike.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Hazelcast(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'inmemory', 'hazelcast.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Redis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'inmemory', 'redis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Memcached(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'inmemory', 'memcached.png'))
        super().__init__(id, width, height, icon_path, diagram)

