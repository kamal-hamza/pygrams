import os
from pygrams.core.node import Node

class RouteFilters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'route-filters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DnsZones(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'dns-zones.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationSecurityGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'application-security-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExpressrouteCircuits(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'expressroute-circuits.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrafficManagerProfiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'traffic-manager-profiles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkWatcher(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'network-watcher.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PublicIpAddresses(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'public-ip-addresses.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OnPremisesDataGateways(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'on-premises-data-gateways.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualNetworks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'virtual-networks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RouteTables(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'route-tables.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DdosProtectionPlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'ddos-protection-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Connections(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'connections.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'application-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DnsPrivateZones(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'dns-private-zones.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Subnets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'subnets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CdnProfiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'cdn-profiles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'load-balancers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateEndpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'private-endpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FrontDoors(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'front-doors.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkInterfaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'network-interfaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualNetworkClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'virtual-network-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ReservedIpAddressesClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'reserved-ip-addresses-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualWans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'virtual-wans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkSecurityGroupsClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'network-security-groups-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualNetworkGateways(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'virtual-network-gateways.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceEndpointPolicies(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'service-endpoint-policies.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LocalNetworkGateways(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'network', 'local-network-gateways.png'))
        super().__init__(id, width, height, icon_path, diagram)

