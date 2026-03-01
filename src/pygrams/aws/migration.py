import os
from pygrams.core.node import Node

class ServerMigrationService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'server-migration-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationDiscoveryService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'application-discovery-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TransferForSftp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'transfer-for-sftp.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MigrationAndTransfer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'migration-and-transfer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Datasync(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'datasync.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseMigrationService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'database-migration-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Snowball(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'snowball.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudendureMigration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'cloudendure-migration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MigrationHub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'migration-hub.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatasyncAgent(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'datasync-agent.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SnowballEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'snowball-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Snowmobile(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'migration', 'snowmobile.png'))
        super().__init__(id, width, height, icon_path, diagram)

