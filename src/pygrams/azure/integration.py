import os
from pygrams.core.node import Node

class PartnerNamespace(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'partner-namespace.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventGridTopics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'event-grid-topics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureStackEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'azure-stack-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogicAppsCustomConnector(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'logic-apps-custom-connector.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IntegrationServiceEnvironments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'integration-service-environments.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppConfiguration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'app-configuration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Relays(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'relays.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventGridDomains(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'event-grid-domains.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiForFhir(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'api-for-fhir.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureServiceBus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'azure-service-bus.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PowerPlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'power-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataCatalog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'data-catalog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceCatalogManagedApplicationDefinitions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'service-catalog-managed-application-definitions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogicApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'logic-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiConnections(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'api-connections.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemTopic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'system-topic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IntegrationEnvironments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'integration-environments.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IntegrationAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'integration-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SoftwareAsAService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'software-as-a-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SendgridAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'sendgrid-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSqlServerStretchDatabases(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'azure-sql-server-stretch-databases.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDataCatalog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'azure-data-catalog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlDataWarehouses(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'sql-data-warehouses.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'api-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceBusRelays(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'service-bus-relays.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventGridSubscriptions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'event-grid-subscriptions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureApiForFhir(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'azure-api-for-fhir.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceBus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'service-bus.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDataboxGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'azure-databox-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorsimpleDeviceManagers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'storsimple-device-managers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataFactories(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'data-factories.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PartnerTopic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'partner-topic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PartnerRegistration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'partner-registration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiManagementServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'integration', 'api-management-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

