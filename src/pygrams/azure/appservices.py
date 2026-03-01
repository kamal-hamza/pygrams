import os
from pygrams.core.node import Node

class AppServiceCertificates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'app-service-certificates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServiceEnvironments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'app-service-environments.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServiceDomains(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'app-service-domains.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CdnProfiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'cdn-profiles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'app-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NotificationHubs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'notification-hubs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CognitiveSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'cognitive-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServicePlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'appservices', 'app-service-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

