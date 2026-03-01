import os
from pygrams.core.node import Node

class PhysicalEntity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'user', 'physical-entity.png'))
        super().__init__(id, width, height, icon_path, diagram)

class User(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'user', 'user.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sensor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'user', 'sensor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Device(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'user', 'device.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Browser(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'user', 'browser.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IntegratedDigitalExperiences(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'user', 'integrated-digital-experiences.png'))
        super().__init__(id, width, height, icon_path, diagram)

