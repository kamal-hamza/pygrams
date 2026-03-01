import os
from pygrams.core.node import Node

class ServerGuard(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'server-guard.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BastionHost(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'bastion-host.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecurityCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'security-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SslCertificates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'ssl-certificates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContentModeration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'content-moderation.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AntiBotService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'anti-bot-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CrowdsourcedSecurityTesting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'crowdsourced-security-testing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdVerification(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'id-verification.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataEncryptionService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'data-encryption-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedSecurityService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'managed-security-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AntiDdosBasic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'anti-ddos-basic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WebApplicationFirewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'web-application-firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudSecurityScanner(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'cloud-security-scanner.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GameShield(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'game-shield.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudFirewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'cloud-firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AntifraudService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'antifraud-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AntiDdosPro(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'anti-ddos-pro.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DbAudit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'security', 'db-audit.png'))
        super().__init__(id, width, height, icon_path, diagram)

