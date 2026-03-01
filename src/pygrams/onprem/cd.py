import os
from pygrams.core.node import Node

class TektonCli(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'cd', 'tekton-cli.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tekton(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'cd', 'tekton.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Spinnaker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'cd', 'spinnaker.png'))
        super().__init__(id, width, height, icon_path, diagram)

