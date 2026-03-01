import os
from pygrams.core.node import Node

class ArtifactManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'artifact-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CodeEditor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'code-editor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CollaborativeDevelopment(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'collaborative-development.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BuildTest(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'build-test.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ReleaseManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'release-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContinuousDeploy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'continuous-deploy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContinuousTesting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'continuous-testing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Devops(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'devops.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Provision(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'provision.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ConfigurationManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'devops', 'configuration-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

