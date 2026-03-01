import os
from pygrams.core.node import Node

class HybridCloudDisasterRecovery(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'hybrid-cloud-disaster-recovery.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ObjectTableStore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'object-table-store.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HybridBackupRecovery(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'hybrid-backup-recovery.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ObjectStorageService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'object-storage-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Imm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'imm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FileStorageHdfs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'file-storage-hdfs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudStorageGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'cloud-storage-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FileStorageNas(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'storage', 'file-storage-nas.png'))
        super().__init__(id, width, height, icon_path, diagram)

