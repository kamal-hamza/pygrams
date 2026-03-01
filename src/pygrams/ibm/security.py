import os
from pygrams.core.node import Node

class Vpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PhysicalSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'physical-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'api-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InfrastructureSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'infrastructure-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'security-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityMonitoringIntelligence(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'security-monitoring-intelligence.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'data-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GovernanceRiskCompliance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'governance-risk-compliance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityProvider(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'identity-provider.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAccessManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'identity-access-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockchainSecurityService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'blockchain-security-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrustendComputing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'security', 'trustend-computing.png'))
        super().__init__(id, width, height, icon_path, diagram)

