import os
from pygrams.core.node import Node

class Waf(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'waf.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Encryption(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'encryption.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdAccessWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'id-access-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudGuard(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'cloud-guard.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ddos(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'ddos.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MaxSecurityZoneWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'max-security-zone-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DdosWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'ddos-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KeyManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'key-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vault(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'vault.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VaultWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'vault-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WafWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'waf-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KeyManagementWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'key-management-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdAccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'id-access.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MaxSecurityZone(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'max-security-zone.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudGuardWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'cloud-guard-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EncryptionWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'security', 'encryption-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

