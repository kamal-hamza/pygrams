import os
from pygrams.core.node import Node

class BlobStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'blob-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'storage-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TableStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'table-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageSyncServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'storage-sync-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureHcpCache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'azure-hcp-cache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataBoxEdgeDataBoxGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'data-box-edge-data-box-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageAccountsClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'storage-accounts-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureStackEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'azure-stack-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataShares(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'data-shares.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ArchiveStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'archive-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NetappFiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'netapp-files.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataLakeStorageGen1(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'data-lake-storage-gen1.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataShareInvitations(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'data-share-invitations.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ImportExportJobs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'import-export-jobs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataBox(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'data-box.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageExplorer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'storage-explorer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataLakeStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'data-lake-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorsimpleDataManagers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'storsimple-data-managers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RecoveryServicesVaults(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'recovery-services-vaults.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Azurefxtedgefiler(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'azurefxtedgefiler.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDataboxGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'azure-databox-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class QueuesStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'queues-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GeneralStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'general-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorsimpleDeviceManagers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'storsimple-device-managers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureNetappFiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'azure-netapp-files.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureFileshares(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'storage', 'azure-fileshares.png'))
        super().__init__(id, width, height, icon_path, diagram)

