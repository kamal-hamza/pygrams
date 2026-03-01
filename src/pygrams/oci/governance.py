import os
from pygrams.core.node import Node

class AuditWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'audit-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Policies(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'policies.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tagging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'tagging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TaggingWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'tagging-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Audit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'audit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CompartmentsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'compartments-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GroupsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'groups-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Compartments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'compartments.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OcidWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'ocid-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PoliciesWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'policies-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ocid(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'ocid.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoggingWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'logging-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Groups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Logging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'governance', 'logging.png'))
        super().__init__(id, width, height, icon_path, diagram)

