import os
from pygrams.core.node import Node

class NetworkingAndContentDelivery(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'networking-and-content-delivery.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudfrontEdgeLocation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'cloudfront-edge-location.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpcTrafficMirroring(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc-traffic-mirroring.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpcPeering(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc-peering.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpnConnection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpn-connection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGatewayEndpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'api-gateway-endpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudfrontStreamingDistribution(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'cloudfront-streaming-distribution.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NatGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'nat-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SiteToSiteVpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'site-to-site-vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Route53(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'route-53.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpcElasticNetworkAdapter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc-elastic-network-adapter.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'internet-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudfront(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'cloudfront.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticLoadBalancing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'elastic-load-balancing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElbApplicationLoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'elb-application-load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElbNetworkLoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'elb-network-load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpcRouter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc-router.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppMesh(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'app-mesh.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TransitGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'transit-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpcCustomerGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc-customer-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GlobalAccelerator(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'global-accelerator.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudfrontDownloadDistribution(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'cloudfront-download-distribution.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Privatelink(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'privatelink.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DirectConnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'direct-connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetworkFirewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'network-firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpcFlowLogs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc-flow-logs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateSubnet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'private-subnet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudMap(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'cloud-map.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RouteTable(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'route-table.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Endpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'endpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Route53HostedZone(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'route-53-hosted-zone.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'api-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nacl(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'nacl.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PublicSubnet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'public-subnet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ClientVpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'client-vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vpc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpcElasticNetworkInterface(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpc-elastic-network-interface.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElbClassicLoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'elb-classic-load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TransitGatewayAttachment(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'transit-gateway-attachment.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VpnGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'network', 'vpn-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

