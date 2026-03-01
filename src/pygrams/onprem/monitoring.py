import os
from pygrams.core.node import Node

class Prometheus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'prometheus.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Newrelic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'newrelic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Humio(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'humio.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PrometheusOperator(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'prometheus-operator.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sentry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'sentry.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Thanos(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'thanos.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cortex(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'cortex.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Zabbix(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'zabbix.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mimir(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'mimir.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nagios(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'nagios.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Grafana(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'grafana.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dynatrace(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'dynatrace.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Splunk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'splunk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Datadog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'monitoring', 'datadog.png'))
        super().__init__(id, width, height, icon_path, diagram)

