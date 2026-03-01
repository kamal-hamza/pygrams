import os
from pygrams.core.node import Node

class GenericOfficeBuilding(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'generic-office-building.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MobileClient(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'mobile-client.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SamlToken(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'saml-token.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SslPadlock(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'ssl-padlock.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TapeStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'tape-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TraditionalServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'traditional-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'internet-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Multimedia(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'multimedia.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GenericFirewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'generic-firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Toolkit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'toolkit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GenericDatabase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'generic-database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class User(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'user.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sdk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'sdk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetAlt2(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'internet-alt2.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Forums(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'forums.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Users(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'users.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetAlt1(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'internet-alt1.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GenericSamlToken(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'generic-saml-token.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Marketplace(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'marketplace.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OfficeBuilding(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'office-building.png'))
        super().__init__(id, width, height, icon_path, diagram)

class General(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'general.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Disk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'disk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GenericSdk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'generic-sdk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Client(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'general', 'client.png'))
        super().__init__(id, width, height, icon_path, diagram)

