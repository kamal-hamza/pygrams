import os
from pygrams.core.node import Node

class ServiceCatalogMad(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'service-catalog-mad.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Compliance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'compliance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureArc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'azure-arc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceGraphExplorer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'resource-graph-explorer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Policy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'policy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Blueprints(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'blueprints.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedApplicationsCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'managed-applications-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourcesProvider(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'resources-provider.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Advisor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'advisor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Alerts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'alerts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MyCustomers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'my-customers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ArcMachines(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'arc-machines.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Monitor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'monitor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationInsights(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'application-insights.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogAnalyticsWorkspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'log-analytics-workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CustomerLockboxForMicrosoftAzure(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'customer-lockbox-for-microsoft-azure.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ActivityLog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'activity-log.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SchedulerJobCollections(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'scheduler-job-collections.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureLighthouse(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'azure-lighthouse.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DiagnosticsSettings(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'diagnostics-settings.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IntuneTrends(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'intune-trends.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostManagementAndBilling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'cost-management-and-billing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RecoveryServicesVaults(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'recovery-services-vaults.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceProviders(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'service-providers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Metrics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'metrics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Machinesazurearc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'machinesazurearc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OperationLogClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'operation-log-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Education(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'education.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedDesktop(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'managed-desktop.png'))
        super().__init__(id, width, height, icon_path, diagram)

class UniversalPrint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'universal-print.png'))
        super().__init__(id, width, height, icon_path, diagram)

class UserPrivacy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'user-privacy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Solutions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'solutions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutomationAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'managementgovernance', 'automation-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

