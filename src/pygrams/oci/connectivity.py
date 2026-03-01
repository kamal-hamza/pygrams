import os
from pygrams.core.node import Node

class FastConnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'fast-connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Backbone(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'backbone.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DisconnectedRegionsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'disconnected-regions-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dns(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'dns.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NatGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'nat-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomerPremisesWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'customer-premises-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DisconnectedRegions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'disconnected-regions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomerDatacenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'customer-datacenter.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CdnWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'cdn-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpnWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'vpn-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomerDatacntrWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'customer-datacntr-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BackboneWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'backbone-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cdn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'cdn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomerPremises(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'customer-premises.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DnsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'dns-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FastConnectWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'fast-connect-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NatGatewayWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'connectivity', 'nat-gateway-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

