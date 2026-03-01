import os
from pygrams.core.node import Node

class Cloudant(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'cloudant.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Internet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'internet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Scalable(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'scalable.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CognitiveServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'cognitive-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Enterprise(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'enterprise.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InfrastructureSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'infrastructure-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MonitoringLogging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'monitoring-logging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'data-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MicroservicesApplication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'microservices-application.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ObjectStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'object-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TransformationConnectivity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'transformation-connectivity.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GovernanceRiskCompliance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'governance-risk-compliance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Monitoring(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'monitoring.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityProvider(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'identity-provider.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAccessManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'identity-access-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceDiscoveryConfiguration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'service-discovery-configuration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MicroservicesMesh(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'microservices-mesh.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudMessaging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'cloud-messaging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IbmPublicCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'ibm-public-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RetrieveRank(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'retrieve-rank.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PeerCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'peer-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OfflineCapabilities(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'offline-capabilities.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TextToSpeech(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'text-to-speech.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Openwhisk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'openwhisk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IbmContainers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'ibm-containers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'iot-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'general', 'cloud-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

