import os
from pygrams.core.node import Node

class SaasApplications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'saas-applications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Index(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'index.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'app-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Microservice(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'microservice.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RuntimeServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'runtime-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationLogic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'application-logic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiPolyglotRuntimes(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'api-polyglot-runtimes.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiDeveloperPortal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'api-developer-portal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ActionableInsight(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'actionable-insight.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ontology(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'ontology.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VisualRecognition(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'visual-recognition.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotApplication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'iot-application.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Visualization(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'visualization.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Annotate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'annotate.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceBroker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'service-broker.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SpeechToText(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'speech-to-text.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MobileApp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'mobile-app.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EnterpriseApplications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'enterprise-applications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpenSourceTools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'applications', 'open-source-tools.png'))
        super().__init__(id, width, height, icon_path, diagram)

