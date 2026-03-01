import os
from pygrams.core.node import Node

class SimpleStorageServiceS3Object(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'simple-storage-service-s3-object.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FsxForWindowsFileServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'fsx-for-windows-file-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudendureDisasterRecovery(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'cloudendure-disaster-recovery.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EfsInfrequentaccessPrimaryBg(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'efs-infrequentaccess-primary-bg.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticFileSystemEfsFileSystem(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'elastic-file-system-efs-file-system.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleStorageServiceS3Bucket(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'simple-storage-service-s3-bucket.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleStorageServiceS3(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'simple-storage-service-s3.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MultipleVolumesResource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'multiple-volumes-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Snowball(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'snowball.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EfsStandardPrimaryBg(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'efs-standard-primary-bg.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Fsx(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'fsx.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'storage-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Backup(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'backup.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SnowballEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'snowball-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleStorageServiceS3BucketWithObjects(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'simple-storage-service-s3-bucket-with-objects.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Snowmobile(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'snowmobile.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticBlockStoreEbs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'elastic-block-store-ebs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FsxForLustre(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'fsx-for-lustre.png'))
        super().__init__(id, width, height, icon_path, diagram)

class S3Glacier(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 's3-glacier.png'))
        super().__init__(id, width, height, icon_path, diagram)

class S3ObjectLambdaAccessPoints(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 's3-object-lambda-access-points.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageGatewayVirtualTapeLibrary(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'storage-gateway-virtual-tape-library.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Storage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SnowFamilySnowballImportExport(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'snow-family-snowball-import-export.png'))
        super().__init__(id, width, height, icon_path, diagram)

class S3GlacierArchive(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 's3-glacier-archive.png'))
        super().__init__(id, width, height, icon_path, diagram)

class S3AccessPoints(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 's3-access-points.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticBlockStoreEbsSnapshot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'elastic-block-store-ebs-snapshot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageGatewayNonCachedVolume(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'storage-gateway-non-cached-volume.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageGatewayCachedVolume(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'storage-gateway-cached-volume.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticFileSystemEfs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'elastic-file-system-efs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticBlockStoreEbsVolume(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 'elastic-block-store-ebs-volume.png'))
        super().__init__(id, width, height, icon_path, diagram)

class S3GlacierVault(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'storage', 's3-glacier-vault.png'))
        super().__init__(id, width, height, icon_path, diagram)

