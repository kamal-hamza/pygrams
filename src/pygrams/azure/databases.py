import os
from pygrams.core.node import Node

class ManagedDatabase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'managed-database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SsisLiftAndShiftIr(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'ssis-lift-and-shift-ir.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CacheRedis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'cache-redis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlServerRegistries(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'sql-server-registries.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticJobAgents(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'elastic-job-agents.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InstancePools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'instance-pools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDatabaseMysqlServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-database-mysql-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzurePurviewAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-purview-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'virtual-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDataExplorerClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-data-explorer-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlDatabase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'sql-database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSynapseAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-synapse-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSqlServerStretchDatabases(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-sql-server-stretch-databases.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-sql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlDataWarehouses(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'sql-data-warehouses.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDatabasePostgresqlServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-database-postgresql-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSqlVm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-sql-vm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSqlEdge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-sql-edge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'sql-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDatabaseMariadbServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-database-mariadb-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataFactories(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'data-factories.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OracleDatabase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'oracle-database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureCosmosDb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-cosmos-db.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDatabaseMigrationServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-database-migration-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlElasticPools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'sql-elastic-pools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureDatabasePostgresqlServerGroup(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'azure-database-postgresql-server-group.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SqlManagedInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'databases', 'sql-managed-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

