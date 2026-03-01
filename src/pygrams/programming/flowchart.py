import os
from pygrams.core.node import Node

class ManualLoop(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'manual-loop.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Document(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'document.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Decision(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'decision.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InternalStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'internal-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Inspection(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'inspection.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManualInput(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'manual-input.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Action(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'action.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InputOutput(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'input-output.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Database(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoopLimit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'loop-limit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StoredData(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'stored-data.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StartEnd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'start-end.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Delay(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'delay.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MultipleDocuments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'multiple-documents.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OffPageConnectorLeft(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'off-page-connector-left.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SummingJunction(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'summing-junction.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Merge(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'merge.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PredefinedProcess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'predefined-process.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Display(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'display.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sort(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'sort.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Or(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'or.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Preparation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'preparation.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OffPageConnectorRight(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'off-page-connector-right.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Collate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'flowchart', 'collate.png'))
        super().__init__(id, width, height, icon_path, diagram)

