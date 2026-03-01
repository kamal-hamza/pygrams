import os
from pygrams.core.node import Node

class Signalr(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'signalr.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MediaServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'media-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServiceCertificates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'app-service-certificates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CognitiveServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'cognitive-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServiceEnvironments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'app-service-environments.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PowerPlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'power-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServiceDomains(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'app-service-domains.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiConnections(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'api-connections.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureMediaService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'azure-media-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Search(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSpringApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'azure-spring-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'app-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'api-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NotificationHubNamespaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'notification-hub-namespaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FrontDoorAndCdnProfiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'front-door-and-cdn-profiles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StaticApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'static-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppSpace(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'app-space.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CognitiveSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'cognitive-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServicePlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'app-service-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiManagementServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'web', 'api-management-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

