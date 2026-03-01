import os
from pygrams.core.node import Node

class Pulumi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'iac', 'pulumi.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Atlantis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'iac', 'atlantis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Puppet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'iac', 'puppet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Awx(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'iac', 'awx.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ansible(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'iac', 'ansible.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Terraform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'iac', 'terraform.png'))
        super().__init__(id, width, height, icon_path, diagram)

