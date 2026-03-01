import os
from pygrams.core.node import Node

class Qdrant(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'qdrant.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Influxdb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'influxdb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Clickhouse(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'clickhouse.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Janusgraph(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'janusgraph.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cockroachdb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'cockroachdb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Oracle(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'oracle.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Hbase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'hbase.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Druid(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'druid.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Postgresql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'postgresql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Duckdb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'duckdb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Neo4J(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'neo4j.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cassandra(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'cassandra.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Scylla(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'scylla.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mysql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'mysql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Couchdb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'couchdb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Couchbase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'couchbase.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mssql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'mssql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dgraph(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'dgraph.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mongodb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'mongodb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mariadb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'database', 'mariadb.png'))
        super().__init__(id, width, height, icon_path, diagram)

