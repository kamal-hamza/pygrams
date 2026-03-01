import os
from pygrams.core.node import Node

class AzureAdB2C(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-ad-b2c.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiProxy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'api-proxy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GlobalSecureAccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'global-secure-access.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ConditionalAccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'conditional-access.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdIdentityProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-ad-identity-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ActiveDirectoryConnectHealth(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'active-directory-connect-health.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AadLicenses(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'aad-licenses.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedIdentities(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'managed-identities.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AdministrativeUnits(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'administrative-units.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraDomainServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'entra-domain-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppRegistrations(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'app-registrations.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetAccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'internet-access.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ActiveDirectory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'active-directory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExternalIdentities(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'external-identities.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraManagedIdentities(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'entra-managed-identities.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AdB2C(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'ad-b2c.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdPrivilegeIdentityManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-ad-privilege-identity-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomAzureAdRoles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'custom-azure-ad-roles.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdDomainServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-ad-domain-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AdIdentityProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'ad-identity-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrivateAccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'private-access.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Users(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'users.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureInformationProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-information-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraIdProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'entra-id-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AdPrivilegedIdentityManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'ad-privileged-identity-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdPrivlegedIdentityManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-ad-privleged-identity-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TenantProperties(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'tenant-properties.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureActiveDirectory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-active-directory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraVerifiedId(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'entra-verified-id.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityGovernance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'identity-governance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class UserSettings(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'user-settings.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraConnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'entra-connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AccessReview(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'access-review.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Groups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EntraPrivlegedIdentityManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'entra-privleged-identity-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Security(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAdRolesAndAdministrators(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'azure-ad-roles-and-administrators.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InformationProtection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'information-protection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EnterpriseApplications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'enterprise-applications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VerifiableCredentials(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'verifiable-credentials.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AdDomainServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'identity', 'ad-domain-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

