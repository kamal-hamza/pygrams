import os
from pygrams.core.node import Node

class BatchAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'containers', 'batch-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureRedHatOpenshift(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'containers', 'azure-red-hat-openshift.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceFabricClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'containers', 'service-fabric-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KubernetesServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'containers', 'kubernetes-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'containers', 'app-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerInstances(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'containers', 'container-instances.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerRegistries(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'containers', 'container-registries.png'))
        super().__init__(id, width, height, icon_path, diagram)

