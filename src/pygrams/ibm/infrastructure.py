import os
from pygrams.core.node import Node

class EnterpriseMessaging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'enterprise-messaging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InterserviceCommunication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'interservice-communication.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dashboard(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'dashboard.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventFeed(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'event-feed.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MonitoringLogging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'monitoring-logging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TransformationConnectivity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'transformation-connectivity.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Channels(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'channels.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Monitoring(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'monitoring.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MobileBackend(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'mobile-backend.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancingRouting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'load-balancing-routing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceDiscoveryConfiguration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'service-discovery-configuration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MicroservicesMesh(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'microservices-mesh.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudMessaging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'cloud-messaging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PeerServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'peer-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Diagnostics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'diagnostics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EdgeServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'edge-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InfrastructureServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'infrastructure-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MobileProviderNetwork(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'infrastructure', 'mobile-provider-network.png'))
        super().__init__(id, width, height, icon_path, diagram)

