import os
from pygrams.core.node import Node

class Email(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'email.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Telemetry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'telemetry.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EmailWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'email-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SearchWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'search-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HealthCheck(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'health-check.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AlarmWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'alarm-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TelemetryWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'telemetry-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WorkflowWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'workflow-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Events(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'events.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Queue(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'queue.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HealthCheckWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'health-check-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Search(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Alarm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'alarm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class QueueWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'queue-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Notifications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'notifications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'events-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Workflow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'workflow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NotificationsWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'monitoring', 'notifications-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

