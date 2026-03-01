import os
from pygrams.core.node import Node

class DataExplorerClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'data-explorer-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StreamAnalyticsJobs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'stream-analytics-jobs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Databricks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'databricks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataLakeStoreGen1(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'data-lake-store-gen1.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SynapseAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'synapse-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateLinkServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'private-link-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AnalysisServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'analysis-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PowerPlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'power-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataLakeAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'data-lake-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureWorkbooks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'azure-workbooks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDataExplorerClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'azure-data-explorer-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventHubClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'event-hub-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSynapseAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'azure-synapse-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogAnalyticsWorkspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'log-analytics-workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EndpointAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'endpoint-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HdInsightClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'hd-insight-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventHubs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'event-hubs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataFactories(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'data-factories.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PowerBiEmbedded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'power-bi-embedded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDatabricks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'analytics', 'azure-databricks.png'))
        super().__init__(id, width, height, icon_path, diagram)

