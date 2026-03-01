import os
from pygrams.core.node import Node

class SecurityHub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'security-hub.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Waf(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'waf.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Shield(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'shield.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudDirectory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'cloud-directory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityHubFinding(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'security-hub-finding.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamRole(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-role.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CertificateAuthority(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'certificate-authority.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityLake(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'security-lake.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamPermissions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-permissions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Detective(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'detective.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ShieldAdvanced(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'shield-advanced.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Inspector(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'inspector.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SingleSignOn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'single-sign-on.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecretsManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'secrets-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WafFilteringRule(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'waf-filtering-rule.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedMicrosoftAd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'managed-microsoft-ad.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InspectorAgent(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'inspector-agent.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Artifact(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'artifact.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIam(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamAwsStsAlternate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-aws-sts-alternate.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cognito(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'cognito.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamDataEncryptionKey(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-data-encryption-key.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamEncryptedData(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-encrypted-data.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DirectoryService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'directory-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KeyManagementService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'key-management-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamAwsSts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-aws-sts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceAccessManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'resource-access-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleAd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'simple-ad.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FirewallManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'firewall-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AdConnector(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'ad-connector.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamMfaToken(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-mfa-token.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Guardduty(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'guardduty.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CertificateManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'certificate-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamAccessAnalyzer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-access-analyzer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamTemporarySecurityCredential(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-temporary-security-credential.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamAddOn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-add-on.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityIdentityAndCompliance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'security-identity-and-compliance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagementIamLongTermSecurityCredential(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'identity-and-access-management-iam-long-term-security-credential.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Macie(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'macie.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudhsm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'security', 'cloudhsm.png'))
        super().__init__(id, width, height, icon_path, diagram)

