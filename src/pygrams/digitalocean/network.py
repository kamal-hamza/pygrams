import os
from pygrams.core.node import Node

class Domain(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'domain.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Certificate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'certificate.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'internet-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedVpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'managed-vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DomainRegistration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'domain-registration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vpc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'vpc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FloatingIp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'network', 'floating-ip.png'))
        super().__init__(id, width, height, icon_path, diagram)

