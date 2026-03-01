import os
from pygrams.core.node import Node

class Qemu(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'virtualization', 'qemu.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vmware(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'virtualization', 'vmware.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Virtualbox(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'virtualization', 'virtualbox.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Xen(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'virtualization', 'xen.png'))
        super().__init__(id, width, height, icon_path, diagram)

