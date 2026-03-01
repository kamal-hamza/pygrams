import os
from pygrams.core.node import Node

class ElasticComputeService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'elastic-compute-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServerlessAppEngine(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'serverless-app-engine.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerRegistry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'container-registry.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WebAppService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'web-app-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BatchCompute(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'batch-compute.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FunctionCompute(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'function-compute.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticHighPerformanceComputing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'elastic-high-performance-computing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticContainerInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'elastic-container-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'elastic-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'container-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleApplicationServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'simple-application-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceOrchestrationService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'resource-orchestration-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutoScaling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'auto-scaling.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OperationOrchestrationService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'operation-orchestration-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServerLoadBalancer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'compute', 'server-load-balancer.png'))
        super().__init__(id, width, height, icon_path, diagram)

