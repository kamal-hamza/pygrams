import os
from pygrams.core.node import Node

class XRay(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'x-ray.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CommandLineInterface(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'command-line-interface.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Codeartifact(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'codeartifact.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ToolsAndSdks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'tools-and-sdks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Codepipeline(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'codepipeline.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Codebuild(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'codebuild.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudshell(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'cloudshell.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloud9(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'cloud9.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudDevelopmentKit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'cloud-development-kit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Codestar(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'codestar.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloud9Resource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'cloud9-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeveloperTools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'developer-tools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Codecommit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'codecommit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Codedeploy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'devtools', 'codedeploy.png'))
        super().__init__(id, width, height, icon_path, diagram)

