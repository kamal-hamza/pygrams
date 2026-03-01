import os
from pygrams.core.node import Node

class NetworkSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'network-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkTiers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'network-tiers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkIntelligenceCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'network-intelligence-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudIds(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'cloud-ids.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dns(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'dns.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'nat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateServiceConnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'private-service-connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExternalIpAddresses(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'external-ip-addresses.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DedicatedInterconnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'dedicated-interconnect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StandardNetworkTier(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'standard-network-tier.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Armor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'armor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkConnectivityCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'network-connectivity-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualPrivateCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'virtual-private-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Routes(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'routes.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Router(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'router.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PartnerInterconnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'partner-interconnect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cdn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'cdn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FirewallRules(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'firewall-rules.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceMesh(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'service-mesh.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkTopology(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'network-topology.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'load-balancing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PremiumNetworkTier(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'premium-network-tier.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Network(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'network.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrafficDirector(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'network', 'traffic-director.png'))
        super().__init__(id, width, height, icon_path, diagram)

