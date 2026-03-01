import os
from pygrams.core.node import Node

class RedHat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'red-hat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Android(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'android.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Debian(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'debian.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Raspbian(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'raspbian.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ios(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'ios.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Windows(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'windows.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Suse(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'suse.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ubuntu(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'ubuntu.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Centos(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'centos.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LinuxGeneral(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'os', 'linux-general.png'))
        super().__init__(id, width, height, icon_path, diagram)

