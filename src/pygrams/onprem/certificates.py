import os
from pygrams.core.node import Node

class LetsEncrypt(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'certificates', 'lets-encrypt.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CertManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'certificates', 'cert-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

