import os
from pygrams.core.node import Node

class Region(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'region.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpnConnection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'vpn-connection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rules(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'rules.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Enterprise(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'enterprise.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bridge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'bridge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PublicGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'public-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancerListener(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'load-balancer-listener.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DirectLink(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'direct-link.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancerPool(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'load-balancer-pool.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TransitGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'transit-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancingRouting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'load-balancing-routing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Router(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'router.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpnPolicy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'vpn-policy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Subnet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'subnet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'internet-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vpc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'vpc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpnGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'vpn-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FloatingIp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'network', 'floating-ip.png'))
        super().__init__(id, width, height, icon_path, diagram)

