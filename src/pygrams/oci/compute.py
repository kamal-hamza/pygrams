import os
from pygrams.core.node import Node

class Functions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'functions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutoscaleWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'autoscale-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Oke(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'oke.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Container(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'container.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BmWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'bm-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'vm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'bm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FunctionsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'functions-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InstancePools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'instance-pools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OcirWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'ocir-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InstancePoolsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'instance-pools-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'vm-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ocir(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'ocir.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OkeWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'oke-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'container-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Autoscale(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'compute', 'autoscale.png'))
        super().__init__(id, width, height, icon_path, diagram)

