import os
from pygrams.core.node import Node

class MonitoringMetrics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'monitoring-metrics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InformationGovernance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'information-governance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContentManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'content-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ClusterManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'cluster-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ItServiceManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'it-service-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'device-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ProviderCloudPortalService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'provider-cloud-portal-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Management(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PushNotifications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'push-notifications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'api-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'cloud-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'data-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AlertNotification(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'alert-notification.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ProcessManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'process-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceManagementTools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'management', 'service-management-tools.png'))
        super().__init__(id, width, height, icon_path, diagram)

