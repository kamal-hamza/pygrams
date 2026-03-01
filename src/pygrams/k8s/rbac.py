import os
from pygrams.core.node import Node

class Group(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'rbac', 'group.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sa(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'rbac', 'sa.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'rbac', 'rb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class User(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'rbac', 'user.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Role(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'rbac', 'role.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CRole(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'rbac', 'c-role.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Crb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'rbac', 'crb.png'))
        super().__init__(id, width, height, icon_path, diagram)

