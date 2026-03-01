import os
from pygrams.core.node import Node

class DialogFlowEnterpriseEdition(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'dialog-flow-enterprise-edition.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutomlTables(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'automl-tables.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TranslationApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'translation-api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VisionApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'vision-api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class NaturalLanguageApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'natural-language-api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RecommendationsAi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'recommendations-ai.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AiPlatformDataLabelingService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'ai-platform-data-labeling-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutomlVision(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'automl-vision.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VertexAi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'vertex-ai.png'))
        super().__init__(id, width, height, icon_path, diagram)

class JobsApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'jobs-api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VideoIntelligenceApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'video-intelligence-api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Automl(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'automl.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InferenceApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'inference-api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutomlTranslation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'automl-translation.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutomlNaturalLanguage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'automl-natural-language.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutomlVideoIntelligence(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'automl-video-intelligence.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AdvancedSolutionsLab(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'advanced-solutions-lab.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TextToSpeech(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'text-to-speech.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SpeechToText(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'speech-to-text.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AiHub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'ai-hub.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tpu(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'tpu.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AiPlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'ml', 'ai-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

