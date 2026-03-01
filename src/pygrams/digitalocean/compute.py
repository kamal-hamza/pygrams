import os
from pygrams.core.node import Node

class Docker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'docker.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Droplet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'droplet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class K8SCluster(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'k8s-cluster.png'))
        super().__init__(id, width, height, icon_path, diagram)

class K8SNodePool(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'k8s-node-pool.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DropletSnapshot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'droplet-snapshot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Containers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'containers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class K8SNode(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'k8s-node.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DropletConnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'compute', 'droplet-connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

