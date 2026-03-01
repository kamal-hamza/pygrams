import os
from pygrams.core.node import Node

class RdCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'rd-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CodePipeline(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'code-pipeline.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockchainAsAService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'blockchain-as-a-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Yida(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'yida.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SmartConversationAnalysis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'smart-conversation-analysis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DirectMail(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'direct-mail.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PerformanceTestingService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'performance-testing-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MessageNotificationService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'message-notification-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'api-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpenSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'open-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NodeJsPerformancePlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'node-js-performance-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BeeBot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'bee-bot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudCallCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'cloud-call-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'application', 'log-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

