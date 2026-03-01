import os
from pygrams.core.node import Node

class DmsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dms-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseServiceWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'database-service-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataflowApacheWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dataflow-apache-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Science(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'science.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BigdataServiceWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'bigdata-service-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DcatWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dcat-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StreamWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'stream-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutonomousWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'autonomous-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Autonomous(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'autonomous.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Stream(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'stream.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataflowApache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dataflow-apache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ScienceWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'science-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DisWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dis-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BigdataService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'bigdata-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DatabaseService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'database-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dcat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dcat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dms(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'database', 'dms.png'))
        super().__init__(id, width, height, icon_path, diagram)

