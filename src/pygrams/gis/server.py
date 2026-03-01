import os
from pygrams.core.node import Node

class Deegree(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'deegree.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pycsw(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'pycsw.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kepler(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'kepler.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geohealthcheck(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'geohealthcheck.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pygeoapi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'pygeoapi.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Actinia(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'actinia.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mviewer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'mviewer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geowebcache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'geowebcache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class QgisServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'qgis-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geonetwork(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'geonetwork.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mapstore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'mapstore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Baremaps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'baremaps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geonode(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'geonode.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geomapfish(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'geomapfish.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mapserver(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'mapserver.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Georchestra(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'georchestra.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Zooproject(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'zooproject.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geomesa(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'geomesa.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PgTileserv(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'pg_tileserv.png'))
        super().__init__(id, width, height, icon_path, diagram)

class G3WSuite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'g3w-suite.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geoserver(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'geoserver.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mapproxy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'server', 'mapproxy.png'))
        super().__init__(id, width, height, icon_path, diagram)

