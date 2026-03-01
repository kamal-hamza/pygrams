import os
from pygrams.core.node import Node

class ApsaradbRedis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-redis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbPostgresql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-postgresql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbPolardb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-polardb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HybriddbForMysql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'hybriddb-for-mysql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataTransmissionService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'data-transmission-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbMemcache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-memcache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseBackupService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'database-backup-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbSqlserver(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-sqlserver.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DisributeRelationalDatabaseService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'disribute-relational-database-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbCassandra(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-cassandra.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbPpas(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-ppas.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GraphDatabaseService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'graph-database-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbOceanbase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-oceanbase.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RelationalDatabaseService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'relational-database-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbHbase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-hbase.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataManagementService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'data-management-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApsaradbMongodb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'database', 'apsaradb-mongodb.png'))
        super().__init__(id, width, height, icon_path, diagram)

