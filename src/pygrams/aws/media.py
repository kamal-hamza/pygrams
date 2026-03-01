import os
from pygrams.core.node import Node

class KinesisVideoStreams(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'kinesis-video-streams.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MediaServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'media-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalLive(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-live.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalMediaconvert(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-mediaconvert.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalMediastore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-mediastore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalMediatailor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-mediatailor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalDelta(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-delta.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalConductor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-conductor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalMedialive(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-medialive.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalMediapackage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-mediapackage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticTranscoder(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elastic-transcoder.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElementalMediaconnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'media', 'elemental-mediaconnect.png'))
        super().__init__(id, width, height, icon_path, diagram)

