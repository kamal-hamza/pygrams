import os
from pygrams.core.node import Node

class DevtestLabs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'devtest-labs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ChangeAnalysis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'change-analysis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Repos(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'repos.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LabAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'lab-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Boards(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'boards.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadTesting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'load-testing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CodeOptimization(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'code-optimization.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiConnections(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'api-connections.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LabServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'lab-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationInsights(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'application-insights.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDevops(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'azure-devops.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TestPlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'test-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Devops(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'devops.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DevopsStarter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'devops-starter.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudtest(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'cloudtest.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Artifacts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'artifacts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiManagementServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'api-management-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pipelines(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'devops', 'pipelines.png'))
        super().__init__(id, width, height, icon_path, diagram)

