import os
from pygrams.core.node import Node

class ServiceGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'service-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RouteTableWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'route-table-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancerWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'load-balancer-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FirewallWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'firewall-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vcn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'vcn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'internet-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceGatewayWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'service-gateway-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityLists(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'security-lists.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Drg(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'drg.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityListsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'security-lists-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VcnWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'vcn-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetGatewayWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'internet-gateway-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RouteTable(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'route-table.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DrgWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'network', 'drg-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

