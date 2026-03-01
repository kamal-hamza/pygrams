import os
from pygrams.core.node import Node

class AzureFirewallPolicy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'azure-firewall-policy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DnsPrivateResolver(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'dns-private-resolver.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IpGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'ip-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RouteFilters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'route-filters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PublicIpAddressesClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'public-ip-addresses-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancerHub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'load-balancer-hub.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DnsZones(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'dns-zones.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firewalls(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'firewalls.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AtmMultistack(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'atm-multistack.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ConnectedCache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'connected-cache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExpressrouteCircuits(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'expressroute-circuits.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WebApplicationFirewallPolicieswaf(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'web-application-firewall-policieswaf.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'nat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrafficManagerProfiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'traffic-manager-profiles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkWatcher(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'network-watcher.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateLinkServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'private-link-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PublicIpAddresses(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'public-ip-addresses.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OnPremisesDataGateways(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'on-premises-data-gateways.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualNetworks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'virtual-networks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RouteTables(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'route-tables.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bastions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'bastions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureFirewallManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'azure-firewall-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DdosProtectionPlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'ddos-protection-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Connections(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'connections.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PublicIpPrefixes(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'public-ip-prefixes.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ProximityPlacementGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'proximity-placement-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureCommunicationsGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'azure-communications-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceManagementPrivateLink(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'resource-management-private-link.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CdnProfiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'cdn-profiles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadBalancers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'load-balancers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualRouter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'virtual-router.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateLinkService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'private-link-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualNetworksClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'virtual-networks-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrafficController(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'traffic-controller.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualWanHub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'virtual-wan-hub.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkInterfaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'network-interfaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationGateways(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'application-gateways.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkSecurityGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'network-security-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ReservedIpAddressesClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'reserved-ip-addresses-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SpotVm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'spot-vm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FrontDoorAndCdnProfiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'front-door-and-cdn-profiles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DnsMultistack(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'dns-multistack.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SpotVmss(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'spot-vmss.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualWans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'virtual-wans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Subnet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'subnet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateLink(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'private-link.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualNetworkGateways(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'virtual-network-gateways.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IpAddressManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'ip-address-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DnsSecurityPolicy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'dns-security-policy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceEndpointPolicies(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'service-endpoint-policies.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LocalNetworkGateways(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'networking', 'local-network-gateways.png'))
        super().__init__(id, width, height, icon_path, diagram)

