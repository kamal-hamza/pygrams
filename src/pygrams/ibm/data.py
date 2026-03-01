import os
from pygrams.core.node import Node

class ConversationTrainedDeployed(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'conversation-trained-deployed.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EnterpriseData(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'enterprise-data.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataSources(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'data-sources.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FileRepository(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'file-repository.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Model(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'model.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceRegistry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'device-registry.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Caches(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'caches.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EnterpriseUserDirectory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'enterprise-user-directory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TmsDataInterface(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'tms-data-interface.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceIdentityService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'device-identity-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GroundTruth(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'ground-truth.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'data', 'data-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

