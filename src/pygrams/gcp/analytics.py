import os
from pygrams.core.node import Node

class Dataflow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'dataflow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dataprep(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'dataprep.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dataproc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'dataproc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataCatalog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'data-catalog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Looker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'looker.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Composer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'composer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Datalab(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'datalab.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bigquery(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'bigquery.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Genomics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'genomics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataFusion(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'data-fusion.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pubsub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'analytics', 'pubsub.png'))
        super().__init__(id, width, height, icon_path, diagram)

