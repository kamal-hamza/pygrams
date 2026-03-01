import os
from pygrams.core.node import Node

class Gitlabci(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'gitlabci.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Teamcity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'teamcity.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Concourseci(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'concourseci.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Zuulci(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'zuulci.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Droneci(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'droneci.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Circleci(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'circleci.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Jenkins(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'jenkins.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GithubActions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'github-actions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Travisci(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'ci', 'travisci.png'))
        super().__init__(id, width, height, icon_path, diagram)

