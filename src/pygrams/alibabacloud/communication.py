import os
from pygrams.core.node import Node

class MobilePush(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'communication', 'mobile-push.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DirectMail(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'communication', 'direct-mail.png'))
        super().__init__(id, width, height, icon_path, diagram)

