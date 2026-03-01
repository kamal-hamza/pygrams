import os
from pygrams.core.node import Node

class BlockStorageCloneWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'block-storage-clone-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BackupRestore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'backup-restore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Buckets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'buckets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageGatewayWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'storage-gateway-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockStorageClone(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'block-storage-clone.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ObjectStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'object-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticPerformanceWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'elastic-performance-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'storage-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FileStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'file-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ObjectStorageWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'object-storage-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticPerformance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'elastic-performance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BucketsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'buckets-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockStorageWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'block-storage-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BackupRestoreWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'backup-restore-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataTransferWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'data-transfer-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FileStorageWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'file-storage-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataTransfer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'data-transfer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'storage', 'block-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

