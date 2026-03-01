import os
from pygrams.core.node import Node

class Gitea(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'vcs', 'gitea.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Svn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'vcs', 'svn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Git(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'vcs', 'git.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Github(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'vcs', 'github.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gitlab(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'vcs', 'gitlab.png'))
        super().__init__(id, width, height, icon_path, diagram)

