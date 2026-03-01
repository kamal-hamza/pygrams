import os
from pygrams.core.node import Node

class IotRule(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-rule.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAnalyticsDataSet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-analytics-data-set.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotEvents(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-events.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotSensor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-sensor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAnalyticsDataStore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-analytics-data-store.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCart(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-cart.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotHouse(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-house.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternetOfThings(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'internet-of-things.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Freertos(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'freertos.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotHttp2(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-http2.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotOverTheAirUpdate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-over-the-air-update.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotUtility(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-utility.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAlexaEcho(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-alexa-echo.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAnalyticsChannel(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-analytics-channel.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotPolicy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-policy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotDeviceGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-device-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotActuator(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-actuator.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAction(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-action.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotWindfarm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-windfarm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotDesiredState(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-desired-state.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotFireTvStick(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-fire-tv-stick.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotHttp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-http.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAnalyticsPipeline(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-analytics-pipeline.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotTravel(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-travel.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAnalyticsNotebook(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-analytics-notebook.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotFireTv(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-fire-tv.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotFactory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-factory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotPolicyEmergency(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-policy-emergency.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCoffeePot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-coffee-pot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotGreengrassConnector(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-greengrass-connector.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAlexaVoiceService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-alexa-voice-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotDoorLock(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-door-lock.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotThingsGraph(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-things-graph.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotJobs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-jobs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotButton(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-button.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCar(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-car.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotTopic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-topic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCamera(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-camera.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Iot1Click(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-1-click.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotHardwareBoard(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-hardware-board.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotShadow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-shadow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotMedicalEmergency(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-medical-emergency.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotDeviceManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-device-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAlexaSkill(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-alexa-skill.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotSimulator(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-simulator.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotLightbulb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-lightbulb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotThermostat(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-thermostat.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotBicycle(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-bicycle.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotGeneric(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-generic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotReportedState(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-reported-state.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAlexaEnabledDevice(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-alexa-enabled-device.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotDeviceDefender(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-device-defender.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotSitewise(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-sitewise.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-core.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotLambda(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-lambda.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotGreengrass(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-greengrass.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotMqtt(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-mqtt.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotServo(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-servo.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotBank(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-bank.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotCertificate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-certificate.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'iot', 'iot-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

