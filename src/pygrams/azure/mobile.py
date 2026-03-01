import os
from pygrams.core.node import Node

class MobileEngagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'mobile', 'mobile-engagement.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PowerPlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'mobile', 'power-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'mobile', 'app-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServiceMobile(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'mobile', 'app-service-mobile.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NotificationHubs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'mobile', 'notification-hubs.png'))
        super().__init__(id, width, height, icon_path, diagram)

