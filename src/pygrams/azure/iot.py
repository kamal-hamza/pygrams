import os
from pygrams.core.node import Node

class IotHub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'iot-hub.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TimeSeriesInsightsAccessPolicies(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'time-series-insights-access-policies.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'iot-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Windows10CoreServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'windows10-core-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TimeSeriesInsightsEventSources(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'time-series-insights-event-sources.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sphere(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'sphere.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioClassicWebServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'machine-learning-studio-classic-web-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StreamAnalyticsJobs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'stream-analytics-jobs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TimeSeriesInsightsEnvironments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'time-series-insights-environments.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioWebServicePlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'machine-learning-studio-web-service-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCentralApplications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'iot-central-applications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioWorkspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'machine-learning-studio-workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TimeSeriesDataSets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'time-series-data-sets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogicApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'logic-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureStack(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'azure-stack.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IndustrialIot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'industrial-iot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventHubClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'event-hub-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TimeSeriesInsightsEventsSources(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'time-series-insights-events-sources.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FunctionApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'function-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Windows10IotCoreServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'windows-10-iot-core-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DigitalTwins(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'digital-twins.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StackHciPremium(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'stack-hci-premium.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NotificationHubNamespaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'notification-hub-namespaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotHubSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'iot-hub-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventGridSubscriptions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'event-grid-subscriptions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDataboxGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'azure-databox-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureIotOperations(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'azure-iot-operations.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceProvisioningServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'device-provisioning-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NotificationHubs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'notification-hubs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventHubs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'event-hubs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureCosmosDb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'azure-cosmos-db.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureMapsAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'azure-maps-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Maps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'iot', 'maps.png'))
        super().__init__(id, width, height, icon_path, diagram)

