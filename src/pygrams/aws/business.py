import os
from pygrams.core.node import Node

class AlexaForBusiness(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'business', 'alexa-for-business.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Workmail(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'business', 'workmail.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BusinessApplications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'business', 'business-applications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Chime(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'business', 'chime.png'))
        super().__init__(id, width, height, icon_path, diagram)

