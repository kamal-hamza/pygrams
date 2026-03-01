import os
from pygrams.core.node import Node

class RobomakerCloudExtensionRos(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'robotics', 'robomaker-cloud-extension-ros.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RobomakerSimulator(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'robotics', 'robomaker-simulator.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RobomakerDevelopmentEnvironment(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'robotics', 'robomaker-development-environment.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RobomakerFleetManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'robotics', 'robomaker-fleet-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Robomaker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'robotics', 'robomaker.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Robotics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'robotics', 'robotics.png'))
        super().__init__(id, width, height, icon_path, diagram)

