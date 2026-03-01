import os
from pygrams.core.node import Node

class DeviceCompliance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'device-compliance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TenantStatus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'tenant-status.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceSecurityApple(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'device-security-apple.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ebooks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'ebooks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceEnrollment(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'device-enrollment.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ClientApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'client-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Devices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'devices.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceSecurityGoogle(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'device-security-google.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExchangeAccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'exchange-access.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceConfiguration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'device-configuration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mindaro(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'mindaro.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SoftwareUpdates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'software-updates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Intune(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'intune.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IntuneAppProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'intune-app-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityBaselines(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'security-baselines.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdRolesAndAdministrators(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'azure-ad-roles-and-administrators.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IntuneForEducation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'intune-for-education.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceSecurityWindows(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'intune', 'device-security-windows.png'))
        super().__init__(id, width, height, icon_path, diagram)

