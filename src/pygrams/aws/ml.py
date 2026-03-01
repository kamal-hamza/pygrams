import os
from pygrams.core.node import Node

class Deepracer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'deepracer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bedrock(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'bedrock.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sagemaker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'sagemaker.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SagemakerGroundTruth(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'sagemaker-ground-truth.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Polly(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'polly.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Transcribe(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'transcribe.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MachineLearning(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'machine-learning.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rekognition(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'rekognition.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Lex(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'lex.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Transform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'transform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SagemakerModel(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'sagemaker-model.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SagemakerNotebook(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'sagemaker-notebook.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Deeplens(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'deeplens.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TensorflowOnAws(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'tensorflow-on-aws.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeepLearningContainers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'deep-learning-containers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Translate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'translate.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kendra(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'kendra.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Deepcomposer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'deepcomposer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Textract(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'textract.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeepLearningAmis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'deep-learning-amis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RekognitionVideo(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'rekognition-video.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FraudDetector(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'fraud-detector.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Comprehend(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'comprehend.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Personalize(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'personalize.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApacheMxnetOnAws(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'apache-mxnet-on-aws.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SagemakerTrainingJob(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'sagemaker-training-job.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Forecast(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'forecast.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RekognitionImage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'rekognition-image.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AugmentedAi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'augmented-ai.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticInference(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'elastic-inference.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Q(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'ml', 'q.png'))
        super().__init__(id, width, height, icon_path, diagram)

