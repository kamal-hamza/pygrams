import os
from pygrams.core.node import Node

class DataLakeAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'analytics', 'data-lake-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AnalyticDb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'analytics', 'analytic-db.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElaticMapReduce(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'analytics', 'elatic-map-reduce.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpenSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'analytics', 'open-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ClickHouse(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'analytics', 'click-house.png'))
        super().__init__(id, width, height, icon_path, diagram)

