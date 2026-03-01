import os
from pygrams.core.node import Node

class AzureExperimentationStudio(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'azure-experimentation-studio.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FormRecognizers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'form-recognizers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServerlessSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'serverless-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioClassicWebServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'machine-learning-studio-classic-web-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContentModerators(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'content-moderators.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearning(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'machine-learning.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CognitiveServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'cognitive-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FaceApis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'face-apis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CognitiveServicesDecisions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'cognitive-services-decisions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioWebServicePlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'machine-learning-studio-web-service-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SpeechServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'speech-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class QnaMakers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'qna-makers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GenomicsAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'genomics-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ImmersiveReaders(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'immersive-readers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Personalizers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'personalizers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AiStudio(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'ai-studio.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearningStudioWorkspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'machine-learning-studio-workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureOpenai(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'azure-openai.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BotServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'bot-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureAppliedAiServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'azure-applied-ai-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TranslatorText(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'translator-text.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MetricsAdvisor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'metrics-advisor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AnomalyDetector(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'anomaly-detector.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ComputerVision(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'computer-vision.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Genomics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'genomics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Language(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'language.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomVision(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'custom-vision.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CognitiveSearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'cognitive-search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureObjectUnderstanding(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'azure-object-understanding.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LanguageUnderstanding(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'language-understanding.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bonsai(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'bonsai.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BatchAi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'aimachinelearning', 'batch-ai.png'))
        super().__init__(id, width, height, icon_path, diagram)

