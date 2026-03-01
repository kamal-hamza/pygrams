import os
from pygrams.core.node import Node

class Event(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'event.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Wallet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'wallet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CertificateAuthority(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'certificate-authority.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TransactionManager(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'transaction-manager.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HyperledgerFabric(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'hyperledger-fabric.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Services(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KeyManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'key-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ClientApplication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'client-application.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockchainDeveloper(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'blockchain-developer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Node(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'node.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SmartContract(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'smart-contract.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MessageBus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'message-bus.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Communication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'communication.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExistingEnterpriseSystems(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'existing-enterprise-systems.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Membership(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'membership.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Blockchain(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'blockchain.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MembershipServicesProviderApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'membership-services-provider-api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EventListener(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'event-listener.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ledger(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'ledger.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Consensus(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'blockchain', 'consensus.png'))
        super().__init__(id, width, height, icon_path, diagram)

