import os
from pygrams.core.node import Node

class Memorystore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'database', 'memorystore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firestore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'database', 'firestore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Datastore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'database', 'datastore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'database', 'sql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bigtable(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'database', 'bigtable.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Spanner(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'database', 'spanner.png'))
        super().__init__(id, width, height, icon_path, diagram)

