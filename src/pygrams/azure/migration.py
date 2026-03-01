import os
from pygrams.core.node import Node

class DataBoxEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migration', 'data-box-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MigrationProjects(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migration', 'migration-projects.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseMigrationServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migration', 'database-migration-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataBox(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migration', 'data-box.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RecoveryServicesVaults(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migration', 'recovery-services-vaults.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDatabaseMigrationServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'migration', 'azure-database-migration-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

