import os
from pygrams.core.node import Node

class SimpleQueueServiceSqsQueue(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'simple-queue-service-sqs-queue.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationIntegration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'application-integration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mq(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'mq.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StepFunctions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'step-functions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Appsync(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'appsync.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgePipes(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-pipes.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgeSchema(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-schema.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleNotificationServiceSnsEmailNotification(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'simple-notification-service-sns-email-notification.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Eventbridge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgeEvent(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-event.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgeScheduler(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-scheduler.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventResource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'event-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExpressWorkflows(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'express-workflows.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgeSaasPartnerEventBusResource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-saas-partner-event-bus-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgeDefaultEventBusResource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-default-event-bus-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleNotificationServiceSnsTopic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'simple-notification-service-sns-topic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgeCustomEventBusResource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-custom-event-bus-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleNotificationServiceSnsHttpNotification(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'simple-notification-service-sns-http-notification.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ConsoleMobileApplication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'console-mobile-application.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleNotificationServiceSns(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'simple-notification-service-sns.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventbridgeRule(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'eventbridge-rule.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleQueueServiceSqsMessage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'simple-queue-service-sqs-message.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SimpleQueueServiceSqs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'integration', 'simple-queue-service-sqs.png'))
        super().__init__(id, width, height, icon_path, diagram)

