import os
from pygrams.core.node import Node

class Telegram(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'telegram.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mattermost(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'mattermost.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RocketChat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'rocket-chat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Messenger(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'messenger.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Slack(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'slack.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Discord(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'discord.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Line(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'line.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Teams(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'chat', 'teams.png'))
        super().__init__(id, width, height, icon_path, diagram)

