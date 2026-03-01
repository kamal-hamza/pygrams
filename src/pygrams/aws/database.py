import os
from pygrams.core.node import Node

class RdsPostgresqlInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds-postgresql-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class QuantumLedgerDatabaseQldb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'quantum-ledger-database-qldb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RedshiftDenseComputeNode(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'redshift-dense-compute-node.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Redshift(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'redshift.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RdsInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dynamodb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RdsOracleInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds-oracle-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticacheForMemcached(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'elasticache-for-memcached.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbTable(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-table.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticacheForRedis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'elasticache-for-redis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Database(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseMigrationService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'database-migration-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Aurora(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'aurora.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbAttribute(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-attribute.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Timestream(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'timestream.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AuroraInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'aurora-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbStreams(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-streams.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbGlobalSecondaryIndex(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-global-secondary-index.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RdsMysqlInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds-mysql-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbDax(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-dax.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbItem(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-item.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RedshiftDenseStorageNode(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'redshift-dense-storage-node.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbAttributes(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-attributes.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RdsMariadbInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds-mariadb-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Neptune(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'neptune.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamodbItems(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'dynamodb-items.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rds(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticacheCacheNode(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'elasticache-cache-node.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DocumentdbMongodbCompatibility(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'documentdb-mongodb-compatibility.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RdsOnVmware(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds-on-vmware.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseMigrationServiceDatabaseMigrationWorkflow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'database-migration-service-database-migration-workflow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Elasticache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'elasticache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KeyspacesManagedApacheCassandraService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'keyspaces-managed-apache-cassandra-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RdsSqlServerInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'database', 'rds-sql-server-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

