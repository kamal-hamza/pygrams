import os
from pygrams.core.node import Node

class AppSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'enterprisesearch', 'app-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Crawler(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'enterprisesearch', 'crawler.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WorkplaceSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'enterprisesearch', 'workplace-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EnterpriseSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'enterprisesearch', 'enterprise-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SiteSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'enterprisesearch', 'site-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

