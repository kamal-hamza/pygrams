import os
from pygrams.core.node import Node

class ChangeAnalysis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'change-analysis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutoScale(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'auto-scale.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureMonitorsForSapSolutions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'azure-monitors-for-sap-solutions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Logs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'logs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkWatcher(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'network-watcher.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureWorkbooks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'azure-workbooks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Monitor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'monitor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationInsights(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'application-insights.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogAnalyticsWorkspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'log-analytics-workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ActivityLog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'activity-log.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DiagnosticsSettings(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'diagnostics-settings.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Metrics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'monitor', 'metrics.png'))
        super().__init__(id, width, height, icon_path, diagram)

