import os
from pygrams.core.node import Node

class Functions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'functions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KubernetesEngine(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'kubernetes-engine.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gpu(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'gpu.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ComputeEngine(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'compute-engine.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppEngine(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'app-engine.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OsPatchManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'os-patch-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Run(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'run.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BinaryAuthorization(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'binary-authorization.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OsInventoryManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'os-inventory-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GkeOnPrem(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'gke-on-prem.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OsConfigurationManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'os-configuration-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerOptimizedOs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'compute', 'container-optimized-os.png'))
        super().__init__(id, width, height, icon_path, diagram)

