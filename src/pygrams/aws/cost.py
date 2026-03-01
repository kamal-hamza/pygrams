import os
from pygrams.core.node import Node

class CostManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'cost', 'cost-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SavingsPlans(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'cost', 'savings-plans.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostAndUsageReport(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'cost', 'cost-and-usage-report.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ReservedInstanceReporting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'cost', 'reserved-instance-reporting.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Budgets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'cost', 'budgets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostExplorer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'cost', 'cost-explorer.png'))
        super().__init__(id, width, height, icon_path, diagram)

