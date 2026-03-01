import os
from pygrams.core.node import Node

class SecurityHealthAdvisor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'security-health-advisor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudAssetInventory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'cloud-asset-inventory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecretManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'secret-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityCommandCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'security-command-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Iap(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'iap.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AssuredWorkloads(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'assured-workloads.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Iam(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'iam.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AccessContextManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'access-context-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityScanner(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'security-scanner.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KeyManagementService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'key-management-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CertificateManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'certificate-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CertificateAuthorityService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'certificate-authority-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'security', 'resource-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

