import os
from pygrams.core.node import Node

class ToolsForPowershell(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'tools-for-powershell.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerRegistry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'container-registry.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Code(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'code.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MavenAppEnginePlugin(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'maven-app-engine-plugin.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ToolsForVisualStudio(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'tools-for-visual-studio.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Build(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'build.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SourceRepositories(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'source-repositories.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tasks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'tasks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudShell(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'cloud-shell.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sdk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'sdk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TestLab(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'test-lab.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CodeForIntellij(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'code-for-intellij.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ToolsForEclipse(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'tools-for-eclipse.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GradleAppEnginePlugin(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'gradle-app-engine-plugin.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Scheduler(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'scheduler.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdePlugins(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'ide-plugins.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceCatalog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'devtools', 'service-catalog.png'))
        super().__init__(id, width, height, icon_path, diagram)

