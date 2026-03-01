import os
from pygrams.core.node import Node

class Erlang(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'erlang.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Python(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'python.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ruby(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'ruby.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Scala(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'scala.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cpp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'cpp.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sql(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'sql.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bash(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'bash.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Java(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'java.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rust(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'rust.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Javascript(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'javascript.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Matlab(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'matlab.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Go(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'go.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Csharp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'csharp.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Swift(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'swift.png'))
        super().__init__(id, width, height, icon_path, diagram)

class C(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'c.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Typescript(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'typescript.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Php(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'php.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dart(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'dart.png'))
        super().__init__(id, width, height, icon_path, diagram)

class R(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'r.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Latex(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'latex.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kotlin(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'kotlin.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Elixir(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'elixir.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nodejs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'programming', 'language', 'nodejs.png'))
        super().__init__(id, width, height, icon_path, diagram)

