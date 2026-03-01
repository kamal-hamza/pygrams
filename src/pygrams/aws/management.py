import os
from pygrams.core.node import Node

class ManagedServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'managed-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrustedAdvisorChecklistSecurity(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'trusted-advisor-checklist-security.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerAutomation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-automation.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksLayers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-layers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerMaintenanceWindows(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-maintenance-windows.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudformationChangeSet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudformation-change-set.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudformationTemplate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudformation-template.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CommandLineInterface(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'command-line-interface.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksInstances(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-instances.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrustedAdvisor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'trusted-advisor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerInventory(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-inventory.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AmazonManagedWorkflowsApacheAirflow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'amazon-managed-workflows-apache-airflow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksMonitoring(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-monitoring.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerRunCommand(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-run-command.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksStack(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-stack.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LicenseManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'license-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudwatchEventEventBased(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudwatch-event-event-based.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Opsworks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OrganizationsOrganizationalUnit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'organizations-organizational-unit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class UserNotifications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'user-notifications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Config(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'config.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksDeployments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-deployments.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PersonalHealthDashboard(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'personal-health-dashboard.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudwatchLogs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudwatch-logs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AmazonManagedGrafana(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'amazon-managed-grafana.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerPatchManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-patch-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudwatchEventTimeBased(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudwatch-event-time-based.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Proton(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'proton.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OrganizationsAccount(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'organizations-account.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Codeguru(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'codeguru.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudwatchAlarm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudwatch-alarm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutoScaling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'auto-scaling.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AmazonManagedPrometheus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'amazon-managed-prometheus.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AmazonDevopsGuru(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'amazon-devops-guru.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Organizations(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'organizations.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ControlTower(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'control-tower.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksResources(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-resources.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagementAndGovernance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'management-and-governance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudformationStack(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudformation-stack.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagementConsole(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'management-console.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudtrail(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudtrail.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudwatch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudwatch.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerParameterStore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-parameter-store.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerAppConfig(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-app-config.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceCatalog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'service-catalog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrustedAdvisorChecklistFaultTolerant(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'trusted-advisor-checklist-fault-tolerant.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrustedAdvisorChecklistPerformance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'trusted-advisor-checklist-performance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerOpscenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-opscenter.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OpsworksPermissions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'opsworks-permissions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrustedAdvisorChecklistCost(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'trusted-advisor-checklist-cost.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerStateManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-state-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TrustedAdvisorChecklist(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'trusted-advisor-checklist.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudwatchRule(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudwatch-rule.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudformation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'cloudformation.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WellArchitectedTool(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'well-architected-tool.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SystemsManagerDocuments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'systems-manager-documents.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Chatbot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'management', 'chatbot.png'))
        super().__init__(id, width, height, icon_path, diagram)

