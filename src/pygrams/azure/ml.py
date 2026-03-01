import os
from pygrams.core.node import Node

class CognitiveServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'cognitive-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureOpenAi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'azure-open-ai.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSpeechService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'azure-speech-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioWebServicePlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'machine-learning-studio-web-service-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioWebServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'machine-learning-studio-web-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GenomicsAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'genomics-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioWorkspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'machine-learning-studio-workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BotServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'bot-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningServiceWorkspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'machine-learning-service-workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BatchAi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'ml', 'batch-ai.png'))
        super().__init__(id, width, height, icon_path, diagram)

