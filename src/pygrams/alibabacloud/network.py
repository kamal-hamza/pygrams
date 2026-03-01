import os
from pygrams.core.node import Node

class NatGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'nat-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExpressConnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'express-connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticIpAddress(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'elastic-ip-address.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualPrivateCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'virtual-private-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServerLoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'server-load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudEnterpriseNetwork(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'cloud-enterprise-network.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cdn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'cdn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SmartAccessGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'smart-access-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpnGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'network', 'vpn-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

