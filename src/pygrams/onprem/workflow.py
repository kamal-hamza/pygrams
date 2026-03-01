import os
from pygrams.core.node import Node

class Kubeflow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'workflow', 'kubeflow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Airflow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'workflow', 'airflow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nifi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'workflow', 'nifi.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Digdag(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'workflow', 'digdag.png'))
        super().__init__(id, width, height, icon_path, diagram)

