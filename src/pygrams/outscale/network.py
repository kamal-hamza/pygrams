import os
from pygrams.core.node import Node

class SiteToSiteVpng(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'network', 'site-to-site-vpng.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'network', 'load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Net(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'network', 'net.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NatService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'network', 'nat-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'network', 'internet-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ClientVpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'network', 'client-vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

