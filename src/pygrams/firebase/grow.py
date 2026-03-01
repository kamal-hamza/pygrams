import os
from pygrams.core.node import Node

class AbTesting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'ab-testing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Messaging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'messaging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppIndexing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'app-indexing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RemoteConfig(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'remote-config.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InAppMessaging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'in-app-messaging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DynamicLinks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'dynamic-links.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Predictions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'predictions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Invites(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'grow', 'invites.png'))
        super().__init__(id, width, height, icon_path, diagram)

