import os
from pygrams.core.node import Node

class Pinpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'engagement', 'pinpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomerEngagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'engagement', 'customer-engagement.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleEmailServiceSesEmail(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'engagement', 'simple-email-service-ses-email.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Connect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'engagement', 'connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleEmailServiceSes(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'engagement', 'simple-email-service-ses.png'))
        super().__init__(id, width, height, icon_path, diagram)

