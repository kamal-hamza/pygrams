import os
from pygrams.core.node import Node

class MultifactorAuthentication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'multifactor-authentication.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ConditionalAccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'conditional-access.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdIdentityProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'azure-ad-identity-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'security-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationSecurityGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'application-security-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdRiskySignins(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'azure-ad-risky-signins.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Extendedsecurityupdates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'extendedsecurityupdates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MicrosoftDefenderEasm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'microsoft-defender-easm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExtendedSecurityUpdates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'extended-security-updates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdAuthenticationMethods(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'azure-ad-authentication-methods.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentitySecureScore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'identity-secure-score.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureInformationProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'azure-information-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSentinel(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'azure-sentinel.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MicrosoftDefenderForIot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'microsoft-defender-for-iot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdRiskyUsers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'azure-ad-risky-users.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdPrivlegedIdentityManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'azure-ad-privleged-identity-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MicrosoftDefenderForCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'microsoft-defender-for-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class UserSettings(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'user-settings.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Detonation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'detonation.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sentinel(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'sentinel.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KeyVaults(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'key-vaults.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Defender(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'security', 'defender.png'))
        super().__init__(id, width, height, icon_path, diagram)

