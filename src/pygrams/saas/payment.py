import os
from pygrams.core.node import Node

class Adyen(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'payment', 'adyen.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Stripe(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'payment', 'stripe.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AmazonPay(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'payment', 'amazon-pay.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Paypal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'payment', 'paypal.png'))
        super().__init__(id, width, height, icon_path, diagram)

