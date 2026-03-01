import os
from pygrams.core.node import Node

class Ceph(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'storage', 'ceph.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Portworx(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'storage', 'portworx.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Glusterfs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'storage', 'glusterfs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CephOsd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'storage', 'ceph-osd.png'))
        super().__init__(id, width, height, icon_path, diagram)

