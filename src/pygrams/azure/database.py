import os
from pygrams.core.node import Node

class ElasticDatabasePools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'elastic-database-pools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SsisLiftAndShiftIr(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'ssis-lift-and-shift-ir.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlobStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'blob-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataExplorerClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'data-explorer-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlServers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'sql-servers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlManagedInstances(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'sql-managed-instances.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataLake(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'data-lake.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CacheForRedis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'cache-for-redis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedDatabases(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'managed-databases.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlDatawarehouse(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'sql-datawarehouse.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticJobAgents(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'elastic-job-agents.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlDatabases(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'sql-databases.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SynapseAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'synapse-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InstancePools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'instance-pools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseForPostgresqlServers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'database-for-postgresql-servers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'sql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualDatacenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'virtual-datacenter.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CosmosDb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'cosmos-db.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataFactory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'data-factory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'virtual-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlServerStretchDatabases(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'sql-server-stretch-databases.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseForMysqlServers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'database-for-mysql-servers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlVm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'sql-vm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseForMariadbServers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'database', 'database-for-mariadb-servers.png'))
        super().__init__(id, width, height, icon_path, diagram)

