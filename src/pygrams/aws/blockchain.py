import os
from pygrams.core.node import Node

class QuantumLedgerDatabaseQldb(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'blockchain', 'quantum-ledger-database-qldb.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockchainResource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'blockchain', 'blockchain-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedBlockchain(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'blockchain', 'managed-blockchain.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Blockchain(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'blockchain', 'blockchain.png'))
        super().__init__(id, width, height, icon_path, diagram)

