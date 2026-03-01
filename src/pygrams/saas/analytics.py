import os
from pygrams.core.node import Node

class Snowflake(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'analytics', 'snowflake.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dataform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'analytics', 'dataform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Stitch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'analytics', 'stitch.png'))
        super().__init__(id, width, height, icon_path, diagram)

