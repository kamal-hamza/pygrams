import os
from pygrams.core.node import Node

class LogstashPipeline(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'logstash-pipeline.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Elasticsearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'elasticsearch.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearning(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'machine-learning.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SecuritySettings(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'security-settings.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kibana(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'kibana.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'sql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Alerting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'alerting.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Monitoring(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'monitoring.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SearchableSnapshots(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'searchable-snapshots.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Logstash(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'logstash.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Stack(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'stack.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Beats(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'beats.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MapServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'map-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Maps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'elasticsearch', 'maps.png'))
        super().__init__(id, width, height, icon_path, diagram)

