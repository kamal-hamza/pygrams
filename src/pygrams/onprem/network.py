import os
from pygrams.core.node import Node

class Internet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'internet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Powerdns(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'powerdns.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Envoy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'envoy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pfsense(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'pfsense.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kong(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'kong.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Yarp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'yarp.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Etcd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'etcd.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Opnsense(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'opnsense.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Jbossas(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'jbossas.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Wildfly(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'wildfly.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Istio(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'istio.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bind9(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'bind-9.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pomerium(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'pomerium.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vyos(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'vyos.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Haproxy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'haproxy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CiscoSwitchL3(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'cisco-switch-l3.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CiscoSwitchL2(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'cisco-switch-l2.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Apache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'apache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tyk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'tyk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ambassador(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'ambassador.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpenServiceMesh(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'open-service-mesh.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Zookeeper(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'zookeeper.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nginx(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'nginx.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tomcat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'tomcat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ocelot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'ocelot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Jetty(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'jetty.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gunicorn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'gunicorn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Glassfish(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'glassfish.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Traefik(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'traefik.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Linkerd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'linkerd.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mikrotik(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'mikrotik.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Caddy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'caddy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CiscoRouter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'cisco-router.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Consul(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'network', 'consul.png'))
        super().__init__(id, width, height, icon_path, diagram)

